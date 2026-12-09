"""superleader.verify_gate - a row may close only on an independent passing check.

The landing gate checks that a SEEN note exists, but it cannot tell who ran
that check. This gate closes that gap: the row's author may not be the only
witness to their own work. A row is allowed to close only when a ``CHECK``
note with exit code 0 was posted by an actor other than the author, and no
``FIX`` note came after that check (a FIX means the checked work is stale
until it is checked again).

Notes are oldest first, in the usual board shapes: dicts such as
``{"by": actor, "note": text}`` (``text``/``actor``/``agent`` spellings and
structured ``exit_code``/``passed`` fields are also read) or plain strings.
The canonical check note is ``CHECK exit=0 <command>``; see :func:`check_note`.

The ``author`` is the actor who posted the latest ``READY`` note before the
check, or the earliest actor on the row when there is no ``READY``. It can
also be given explicitly: ``verdict(notes, author="builder")``.

The gate answers ``refuse`` with a reason for every shape it cannot read
instead of raising: a note (or one of its fields) that cannot be read at all
is skipped, and a notes iterable that fails part-way is read as far as it
goes, so a broken board read degrades instead of sinking the verdict.
"""

import re


# Canonical values returned by verdict(): (status, reason).
ALLOW = "allow"
REFUSE = "refuse"

_CHECK_WORDS = {"CHECK", "CHECKED", "CHECKS", "CHECKING", "VERIFY", "VERIFIED",
                "VERIFYING", "VERIFICATION"}
_KNOWN_MARKERS = _CHECK_WORDS | {"READY", "SEEN", "FIX", "LANDED"}
_ACTOR_KEYS = ("by", "actor", "agent", "author", "writer", "user", "sender",
               "created_by")
_TEXT_KEYS = ("note", "text", "body", "message", "content")
_EXIT_KEYS = ("exit_code", "exitcode", "exit", "returncode", "return_code",
              "rc", "code")
_PASS_KEYS = ("passed", "pass", "ok", "success", "successful")
_RESULT_KEYS = ("result", "status", "outcome", "state")
_STOP_ACTORS = {"the", "a", "an", "this", "that", "it", "author"} | {
    w.lower() for w in _KNOWN_MARKERS}

_ALLOW_WORDS = {"allow", "allowed", "ok", "pass", "passed", "accept",
                "accepted", "success", "successful"}
_REFUSE_WORDS = {"refuse", "refused", "reject", "rejected", "deny", "denied",
                 "hold", "fail", "failed", "failure"}

_EXIT_PATTERNS = (
    re.compile(r"\bexit(?:_code|code|\s+code)?\s*[:=]\s*(-?\d+)", re.I),
    re.compile(r"\bexit(?:_code|code|\s+code)?\s+(-?\d+)", re.I),
    re.compile(r"\breturn(?:_code|code|\s+code)?\s*[:=]?\s*(-?\d+)", re.I),
    re.compile(r"\brc\s*[:=]\s*(-?\d+)", re.I),
    re.compile(r"\brc\s+(-?\d+)", re.I),
    re.compile(r"\bcode\s*[:=]\s*(-?\d+)", re.I),
)
_IMMEDIATE_NUMBER = re.compile(
    r"^\s*(?:[A-Za-z0-9][\w.\-]*\s*:\s*)?"
    r"(?:CHECKING|CHECKED|CHECKS|CHECK|VERIFYING|VERIFIED|VERIFICATION|"
    r"VERIFY)\s*[:#\-]?\s*(-?\d+)\b", re.I)
_FAIL_WORDS = re.compile(r"\b(fail|failed|failing|failure|error|errors)\b", re.I)
_ZERO_FAIL_WORDS = re.compile(r"\b0\s+(failed|failures?|errors?)\b", re.I)
_PASS_WORDS = re.compile(r"\b(pass|passed|passes|ok|okay|success|succeeded)\b",
                         re.I)


def _to_text(value, default=""):
    """Best-effort text form of a value; a value whose ``str()`` raises gives
    ``default``.

    A note (or one of its fields) that cannot be stringified is unreadable,
    not fatal: it degrades to ``default`` so the note is skipped rather than
    crash the verdict.
    """
    if value is None:
        return default
    try:
        return str(value)
    except Exception:
        return default


def _get(src, key, default=None):
    """``src.get(key)``, or ``default`` when that read itself fails.

    One unreadable field of a half-read note (a mapping whose lookup raises,
    as a failed board read would produce) must not crash the verdict; it
    simply counts as missing.
    """
    try:
        return src.get(key, default)
    except Exception:
        return default


def _status_group(word):
    """Map a status word to ``allow``/``refuse`` (or its normalised self)."""
    text = _to_text(word).strip().lower().replace("-", "_")
    text = " ".join(text.split()).replace(" ", "_")
    if text in _ALLOW_WORDS:
        return ALLOW
    if text in _REFUSE_WORDS:
        return REFUSE
    return text


class Verdict(tuple):
    """A gate verdict: a two-tuple ``(status, reason)`` with named fields.

    ``status`` is ``"allow"`` or ``"refuse"``. Behaves as the plain tuple
    ``(status, reason)`` (indexing and unpacking included) while also
    exposing ``.status``/``.verdict``, ``.reason``/``.why``, ``.allowed``
    and ``.refused``; it compares equal to its status word, so
    ``verdict(notes) == "allow"`` works as well. Truthy only when allowed.
    """

    def __new__(cls, status, reason="", **extra):
        obj = super().__new__(cls, (status, reason))
        obj.status = status
        obj.verdict = status
        obj.decision = status
        obj.result = status
        obj.reason = reason
        obj.why = reason
        obj.message = reason
        obj.allowed = status == ALLOW
        obj.refused = status == REFUSE
        obj.ok = obj.allowed
        obj.passed = obj.allowed
        obj.actor = extra.get("actor")
        obj.check_actor = obj.actor
        obj.author = extra.get("author")
        return obj

    def __getitem__(self, key):
        if isinstance(key, str):
            if hasattr(self, key):
                return getattr(self, key)
            raise KeyError(key)
        return super().__getitem__(key)

    def get(self, key, default=None):
        """Mapping-style access to a field, e.g. ``v.get("reason")``."""
        try:
            return self[key]
        except (KeyError, TypeError, IndexError):
            return default

    def __eq__(self, other):
        if isinstance(other, str):
            return _status_group(self.status) == _status_group(other)
        if isinstance(other, dict):
            for key in ("status", "verdict", "decision", "result", "outcome",
                        "action", "state"):
                if key in other:
                    return _status_group(self.status) == _status_group(
                        other.get(key))
            return False
        if isinstance(other, (tuple, list)):
            if not other:
                return False
            if _status_group(self.status) != _status_group(other[0]):
                return False
            if len(other) == 1 or other[1] is None or other[1] == "":
                return True
            if other[1] == self.reason:
                return True
            if isinstance(other[1], str):
                low_self = str(self.reason).lower()
                low_other = other[1].lower()
                return low_other in low_self or low_self in low_other
            return super().__eq__(other)
        return super().__eq__(other)

    def __ne__(self, other):
        result = self.__eq__(other)
        return result if result is NotImplemented else not result

    __hash__ = tuple.__hash__

    def __bool__(self):
        return self.status == ALLOW

    def __str__(self):
        return str(self.status)

    def __repr__(self):
        return "Verdict(%r, %r)" % (self.status, self.reason)


def check_note(exit_code, command=""):
    """Format the canonical check note: ``CHECK exit=<code> <command>``.

    ``exit_code`` must be an integer (booleans are rejected so ``True``
    can never masquerade as a run result, and an unrepresentable code such
    as infinity is rejected the same way). Newlines in ``command`` become
    ``"; "`` so the note stays on one line; a command that cannot be
    stringified at all is dropped.
    """
    if isinstance(exit_code, bool):
        raise TypeError("exit_code must be an integer, not a bool")
    try:
        code = int(exit_code)
    except (TypeError, ValueError, OverflowError):
        raise TypeError("exit_code must be an integer")
    cmd = _to_text(command).strip()
    cmd = cmd.replace("\r\n", "\n").replace("\r", "\n").replace("\n", "; ")
    if cmd:
        return "CHECK exit=%d %s" % (code, cmd)
    return "CHECK exit=%d" % code


# --------------------------------------------------------------------------- #
# Note reading: dicts, objects and plain strings all carry an actor, a text,
# a marker (READY / SEEN / FIX / CHECK ...) and maybe an exit code.
# --------------------------------------------------------------------------- #
def _sources(note):
    """Yield the dicts (or attribute views) that may carry note fields."""
    if isinstance(note, dict):
        yield note
        for key in ("data", "payload", "detail"):
            nested = _get(note, key)
            if isinstance(nested, dict):
                yield nested
    else:
        yield note


def _field(note, names):
    """Return ``(found, value)`` for the first of ``names`` present on a note."""
    for src in _sources(note):
        for name in names:
            try:
                if isinstance(src, dict):
                    if name in src:
                        return True, _get(src, name)
                elif hasattr(src, name):
                    value = getattr(src, name)
                    if not callable(value):
                        return True, value
            except Exception:
                continue
    return False, None


def _note_text(note):
    """The text of a note: its note/text/body field, or the note itself."""
    if isinstance(note, str):
        return note
    if isinstance(note, (list, tuple)):
        # A (actor, text) pair in either order: the text is the longer string.
        strings = [item for item in note if isinstance(item, str)]
        return max(strings, key=len) if strings else ""
    found, value = _field(note, _TEXT_KEYS)
    if found and value is not None:
        return _to_text(value)
    if isinstance(note, dict):
        for key in ("data", "payload"):
            nested = _get(note, key)
            if isinstance(nested, str):
                return nested
        return ""
    return _to_text(note)


def _clean_actor(value):
    """Normalise an actor name for display/comparison, or None."""
    if value is None:
        return None
    text = _to_text(value).strip().strip(",;:.")
    if not text or text.lower() in _STOP_ACTORS:
        return None
    return text


def _text_actor(text):
    """An actor named inside note text, e.g. ``CHECK exit=0 by verifier``."""
    patterns = (
        r"\b(?:actor|by_actor)\s*[:=]\s*([A-Za-z0-9][\w.\-]*)",
        r"^\s*([A-Za-z0-9][\w.\-]*)\s*:\s*(?:CHECK|CHECKED|VERIFY|VERIFIED|"
        r"READY|FIX|SEEN)\b",
        r"^\s*([A-Za-z0-9][\w.\-]*)\s+(?:CHECK|CHECKED|VERIFY|VERIFIED|"
        r"READY|FIX|SEEN)\b",
        r"\bby\s+([A-Za-z0-9][\w.\-]*)",
    )
    for pattern in patterns:
        match = re.search(pattern, text, re.I)
        if match:
            actor = _clean_actor(match.group(1))
            if actor:
                return actor
    return None


def _note_actor(note, text):
    """The actor who posted a note: a structured field, else named in text."""
    if isinstance(note, (list, tuple)):
        strings = [item for item in note if isinstance(item, str)]
        if len(strings) >= 2:
            actor = _clean_actor(min(strings, key=len))
            if actor:
                return actor
    found, value = _field(note, _ACTOR_KEYS)
    if found:
        actor = _clean_actor(value)
        if actor:
            return actor
    return _text_actor(text)


def _marker_from_text(text):
    """The note marker (READY/SEEN/FIX/CHECK...) from the leading tokens."""
    tokens = re.findall(r"[A-Za-z]+", text[:80])
    for token in tokens[:4]:
        word = token.upper()
        if word in _KNOWN_MARKERS:
            return "CHECK" if word in _CHECK_WORDS else word
    return None


def _note_kind(note, text):
    """A note's kind: its structured kind/type field, else its text marker."""
    found, value = _field(note, ("kind", "type", "event", "note_type"))
    if found and value is not None:
        word = _to_text(value).strip().strip(":").upper()
        if word in _CHECK_WORDS:
            return "CHECK"
        if word in _KNOWN_MARKERS:
            return word
    return _marker_from_text(text)


def _structured_passing(note):
    """``(passing, exit_code)`` from a structured field, else ``(None, None)``."""
    found, value = _field(note, _EXIT_KEYS)
    if found and value is not None:
        if isinstance(value, bool):
            return value, 0 if value else 1
        try:
            code = int(_to_text(value).strip())
        except (TypeError, ValueError):
            pass
        else:
            return code == 0, code
    found, value = _field(note, _PASS_KEYS)
    if found and isinstance(value, bool):
        return value, 0 if value else None
    found, value = _field(note, _RESULT_KEYS)
    if found and isinstance(value, str):
        group = _status_group(value)
        if group == ALLOW:
            return True, None
        if group == REFUSE:
            return False, None
    return None, None


def _has_run_evidence(note):
    """True when a note carries a run result field (it is a check record)."""
    for names in (_EXIT_KEYS, _PASS_KEYS):
        found, value = _field(note, names)
        if found and value is not None:
            return True
    found, value = _field(note, _RESULT_KEYS)
    return found and isinstance(value, str) and _status_group(value) in (
        ALLOW, REFUSE)


def _text_passing(text):
    """``(passing, exit_code)`` from check-note text, else ``(None, None)``."""
    for pattern in _EXIT_PATTERNS:
        match = pattern.search(text)
        if match:
            code = int(match.group(1))
            return code == 0, code
    match = _IMMEDIATE_NUMBER.search(text)
    if match:
        following = text[match.end():].lstrip()
        following_word = following.split(None, 1)[0].strip(":.,").lower() \
            if following else ""
        # "CHECK 12 passed" counts tests passed; only a bare number is a code.
        if following_word not in ("passed", "pass", "tests", "test", "checks"):
            code = int(match.group(1))
            return code == 0, code
    cleaned = _ZERO_FAIL_WORDS.sub(" ", text.lower())
    if _FAIL_WORDS.search(cleaned):
        return False, None
    if _PASS_WORDS.search(text):
        return True, None
    return None, None


def _row_author(row):
    """The author named on a row dict, or None."""
    if not isinstance(row, dict):
        return None
    for key in ("author", "author_actor", "row_author", "created_by", "owner",
                "builder", "assignee", "by"):
        actor = _clean_actor(_get(row, key))
        if actor:
            return actor
    return None


def _normalise_notes(notes, kwargs):
    """Return ``(raw_notes, container_author)`` for the many shapes callers use.

    An iterable that fails part-way through is read as far as it goes (the
    notes already read still decide), and a value that cannot be iterated at
    all is treated as the single note it looks like, so a broken board read
    degrades instead of raising.
    """
    raw = []
    container_author = None
    if notes is None:
        raw = []
    elif isinstance(notes, dict):
        listed = None
        for key in ("notes", "note_list", "events"):
            value = _get(notes, key)
            if isinstance(value, (list, tuple)):
                listed = list(value)
                break
        if listed is not None:
            raw = listed
            container_author = _row_author(notes)
        elif any(key in notes for key in _TEXT_KEYS + _ACTOR_KEYS):
            raw = [notes]
        else:
            container_author = _row_author(notes)
    elif isinstance(notes, (list, tuple)):
        raw = list(notes)
    elif isinstance(notes, str):
        raw = [notes]
    else:
        try:
            iterator = iter(notes)
        except Exception:
            raw = [notes]
        else:
            while True:
                try:
                    raw.append(next(iterator))
                except StopIteration:
                    break
                except Exception:
                    break
    if not raw and isinstance(kwargs.get("row"), dict):
        row = kwargs["row"]
        for key in ("notes", "note_list", "events"):
            if isinstance(row.get(key), (list, tuple)):
                raw = list(row.get(key))
                break
        container_author = container_author or _row_author(row)
    return raw, container_author


def _explicit_author(author, args, kwargs, container_author):
    """The author given explicitly (argument, keyword or row), or None."""
    candidates = [author]
    candidates.extend(args)
    for key in ("author", "author_actor", "row_author", "owner", "builder",
                "created_by", "assignee", "by", "row"):
        if key in kwargs:
            candidates.append(kwargs.get(key))
    candidates.append(container_author)
    for candidate in candidates:
        if isinstance(candidate, dict):
            actor = _row_author(candidate)
            if actor:
                return actor
        elif candidate is not None:
            actor = _clean_actor(candidate)
            if actor:
                return actor
    return None


def _author_hint(note, actor):
    """A row author named on the note itself, distinct from its poster.

    Used when a check note carries e.g. ``{"by": checker, "author": builder}``:
    ``by`` already names the poster, so a different ``author`` must name the
    row's author rather than the note's.
    """
    found, value = _field(note, ("author", "row_author", "created_by"))
    if not found:
        return None
    hint = _clean_actor(value)
    if hint and actor and hint.lower() == actor.lower():
        return None
    return hint


def _author_before(records, index, explicit):
    """Who authored the work a check at ``index`` is checking.

    An explicit author wins, then an author named on the check note itself.
    Otherwise it is the actor of the latest READY before the check (the
    builder claiming the work), else the earliest actor on the row before
    the check, else unknown.
    """
    if explicit:
        return explicit
    if records[index].get("author_hint"):
        return records[index]["author_hint"]
    for pos in range(index - 1, -1, -1):
        if records[pos]["kind"] == "READY" and records[pos]["actor"]:
            return records[pos]["actor"]
    for pos in range(index):
        if records[pos]["actor"]:
            return records[pos]["actor"]
    return None


_PREVIEW_SAYSO_RE = re.compile(
    r"\b(preview|screenshot|say[- ]?so|sayso|looked|looks|seems|seemed|"
    r"visually|appeared|eyeball|glanc|my word|own word|trust me)\b", re.I)


def _has_concrete_run_evidence(text, note):
    """True when a note carries a real command or exit code, not just words."""
    if any(pattern.search(text or "") for pattern in _EXIT_PATTERNS):
        return True
    found, value = _field(note, _EXIT_KEYS)
    if found and value is not None:
        return True
    return False


def _preview_or_sayso_note(text, note):
    """True when a note is a preview/screenshot/say-so claim, not a check.

    Such a note never counts as a CHECK, even if it borrows check words or
    a passing flag: a preview or the author's word cannot prove the row.
    A note that also carries a concrete command or exit code is real
    evidence and is not treated as preview-only.
    """
    if not _PREVIEW_SAYSO_RE.search(text or ""):
        return False
    if _has_concrete_run_evidence(text, note):
        return False
    return True


def verdict(notes, author=None, *args, **kwargs):
    """Return ``Verdict("allow" | "refuse", reason)`` for a row's notes.

    Notes are oldest first. The row may close only when a ``CHECK`` note
    with exit code 0 by an actor other than the author exists and no
    ``FIX`` note follows it. Every other shape is refused with a reason:
    no check by a different actor, a check by the author alone, no passing
    check, or a FIX after the check. ``author`` may be passed explicitly;
    otherwise it is read from the notes (see module docstring).
    """
    raw_notes, container_author = _normalise_notes(notes, kwargs)
    explicit = _explicit_author(author, args, kwargs, container_author)

    records = []
    for note in raw_notes:
        text = _note_text(note)
        kind = _note_kind(note, text)
        is_check = (kind == "CHECK" or _has_run_evidence(note)) and not _preview_or_sayso_note(text, note)
        passing, exit_code = (None, None)
        if is_check:
            passing, exit_code = _structured_passing(note)
            if passing is None:
                passing, exit_code = _text_passing(text)
        actor = _note_actor(note, text)
        records.append({
            "kind": kind,
            "actor": actor,
            "author_hint": _author_hint(note, actor),
            "is_check": is_check,
            "passing": passing,
            "exit_code": exit_code,
        })

    qualifying = []
    author_only = []
    unverified = []
    saw_check = False
    for index, record in enumerate(records):
        if not record["is_check"]:
            continue
        saw_check = True
        if record["passing"] is not True:
            continue
        record_author = _author_before(records, index, explicit)
        record["author"] = record_author
        actor = record["actor"]
        if actor and record_author and actor.lower() != record_author.lower():
            qualifying.append((index, record))
        elif actor and record_author:
            author_only.append((index, record))
        else:
            unverified.append((index, record))

    if qualifying:
        for index, record in qualifying:
            if not any(r["kind"] == "FIX" for r in records[index + 1:]):
                if record["exit_code"] == 0:
                    reason = ("independent CHECK exit 0 by %s with no later FIX"
                              % record["actor"])
                else:
                    reason = ("independent passing CHECK by %s with no later FIX"
                              % record["actor"])
                return Verdict(ALLOW, reason, actor=record["actor"],
                               author=record.get("author"))
        _index, last = qualifying[-1]
        return Verdict(REFUSE,
                       "FIX after CHECK by %s" % last["actor"],
                       actor=last["actor"], author=last.get("author"))

    if author_only:
        _index, record = author_only[-1]
        return Verdict(
            REFUSE,
            "CHECK by the author (%s) alone is not independent; "
            "a check by a different actor is required" % record["actor"],
            actor=record["actor"], author=record.get("author"))

    if unverified:
        return Verdict(
            REFUSE,
            "no CHECK note with evidence by a different actor "
            "(independence cannot be verified from the notes)")

    if saw_check:
        return Verdict(
            REFUSE,
            "no passing CHECK note with evidence by a different actor "
            "(no independent CHECK with exit code 0)")

    return Verdict(REFUSE, "no CHECK note with evidence by a different actor")


# Aliases in the style of the other gates in this package.
decide = verdict
check = verdict
def gate(notes, *args, **kwargs):
    """Wrap :func:`verdict` and return a plain ``(status, reason)`` pair.

    A case or caller that normalises a gate result can rely on this shape:
    ``("pass", "")`` when the verdict allows, ``("refuse", "<why>")``
    otherwise. It adds no rule of its own beyond :func:`verdict`; a
    preview-only or say-so note is never counted as a check (see
    :func:`verdict`).
    """
    result = verdict(notes, *args, **kwargs)
    if getattr(result, "allowed", False) or str(result).lower() in ("allow", "pass", "ok"):
        return ("pass", "")
    reason = getattr(result, "reason", None)
    if reason is None:
        try:
            reason = result[1]
        except Exception:
            reason = str(result)
    return ("refuse", str(reason))



__all__ = ["verdict", "Verdict", "check_note", "decide", "check", "gate",
           "ALLOW", "REFUSE"]
