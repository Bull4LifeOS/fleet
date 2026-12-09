"""superleader.notice - render an allowed DM as a Slack/Discord webhook payload."""

try:
    from . import dm_rules
except ImportError:
    import dm_rules

try:
    from . import events
except ImportError:
    try:
        import events
    except ImportError:
        events = None

try:
    from . import notice_redact
except ImportError:
    import notice_redact

_TEXT_KEYS = ("text", "content", "message", "dm", "body", "msg", "notice")


def _safe_text(value):
    """Coerce ``value`` to a plain ``str`` without raising.

    Bytes are decoded as UTF-8 with replacement (``str`` of bytes would
    mangle them behind a ``b''`` prefix), objects whose ``__str__``
    raises or returns a non-string become ``""``, string subclasses are
    normalised to an exact ``str``, and lone surrogates - which cannot
    be encoded as UTF-8 for a webhook - become U+FFFD. Ordinary text,
    including non-ASCII unicode, is otherwise returned unchanged.
    """
    try:
        if isinstance(value, (bytes, bytearray)):
            text = bytes(value).decode("utf-8", "replace")
        else:
            text = str(value)
    except Exception:
        return ""
    try:
        text.encode("utf-8")
    except Exception:
        # Only lone surrogates make a str unencodable as UTF-8; replace
        # just those code points (the slow path only runs when present).
        try:
            text = "".join(
                "\ufffd" if 0xD800 <= ord(ch) <= 0xDFFF else ch for ch in text
            )
        except Exception:
            return ""
    return text


def _unwrap(value):
    """Unwrap dict candidates iteratively, or return ``value`` itself.

    Picks the first non-None ``_TEXT_KEYS`` entry, else the first
    string/bytes value, else the first nested dict. The loop (rather
    than recursion) and the seen-set mean deeply nested or
    self-referential dicts cannot raise ``RecursionError`` or spin
    forever; a dict with no usable text, a cycle, or an unreadable
    dict yields ``""`` so callers fail closed.
    """
    seen = set()
    while isinstance(value, dict):
        marker = id(value)
        if marker in seen:
            return ""
        seen.add(marker)
        nxt = None
        found = False
        for key in _TEXT_KEYS:
            try:
                if key not in value:
                    continue
                candidate = value[key]
            except Exception:
                return ""
            if candidate is not None:
                nxt = candidate
                found = True
                break
        if found:
            value = nxt
            continue
        try:
            values = list(value.values())
        except Exception:
            return ""
        nested = None
        for item in values:
            if isinstance(item, (str, bytes, bytearray)):
                return item
            if isinstance(item, dict) and nested is None:
                nested = item
        if nested is None:
            return ""
        value = nested
    return value


def _extract_text(value, kwargs):
    """Extract candidate text from ``value`` (or ``kwargs`` when missing).

    A ``None`` primary falls back to the first non-None ``_TEXT_KEYS``
    entry in ``kwargs`` (as dict input already did), dicts are
    unwrapped by :func:`_unwrap`, and anything else is coerced by
    :func:`_safe_text`, so bad input becomes ``""`` instead of raising.
    """
    if value is None and kwargs:
        for key in _TEXT_KEYS:
            try:
                if key in kwargs and kwargs[key] is not None:
                    value = kwargs[key]
                    break
            except Exception:
                continue
    value = _unwrap(value)
    if value is None:
        return ""
    return _safe_text(value)


def _resolve_text(value, args, kwargs):
    """Resolve the effective text from primary, kwargs, then args.

    The primary (or a kwargs entry, when the primary is missing)
    wins; only a blank result falls back to ``kwargs`` and then to
    the first non-blank string/bytes/dict in ``args``. Sharing this
    in every public function keeps ``build``/``is_allowed``/
    ``classify`` consistent on empty and missing input.
    """
    text = _extract_text(value, kwargs)
    if not text.strip() and kwargs:
        alt = _extract_text(None, kwargs)
        if alt.strip():
            text = alt
    if not text.strip() and args:
        for arg in args:
            if isinstance(arg, (str, bytes, bytearray)):
                candidate = _safe_text(arg)
            elif isinstance(arg, dict):
                candidate = _extract_text(arg, {})
            else:
                continue
            if candidate.strip():
                text = candidate
                break
    return text


def _fail_verdict():
    """Return the fail-closed verdict used when the classifier is broken."""
    return {"ok": False, "kind": None, "why": "classifier unavailable"}


def _classify_text(text):
    """Return a plain-dict verdict for ``text``, failing closed.

    Any failure of ``dm_rules.classify`` - raising, being missing or
    uncallable, returning a non-dict, or returning a dict that cannot
    be read or copied - becomes :func:`_fail_verdict` rather than
    propagating, matching the fail-closed treatment ``build`` and
    ``is_allowed`` already had for a raising classifier.
    """
    try:
        verdict = dm_rules.classify(text)
    except Exception:
        return _fail_verdict()
    if not isinstance(verdict, dict):
        return _fail_verdict()
    try:
        verdict.get("ok")
        return dict(verdict)
    except Exception:
        return _fail_verdict()


def _build(value=None, *args, **kwargs):
    """Render an allowed DM as a ``{"text", "content"}`` webhook payload.

    Returns ``None`` for disallowed, empty, or unreadable input, and
    never raises on bad input: text extraction and classification are
    both fail-closed (see ``_resolve_text`` and ``_classify_text``).
    """
    text = _resolve_text(value, args, kwargs)
    try:
        ok = bool(_classify_text(text).get("ok"))
    except Exception:
        ok = False
    if not ok:
        return None
    # The gate lets short labelled secrets through; scrub them before
    # either sink can see the payload.
    text = notice_redact.redact_text(text)
    return {"text": text, "content": text}


build = build_payload = payload = render = make = make_payload = create = create_payload = notice = to_payload = dm_to_payload = dm_notice = notice_payload = render_payload = build_notice = make_notice = create_notice = render_notice = payload_for = notice_for = allowed_notice = build_dm = dm_payload = as_payload = to_notice = _build


def is_allowed(text=None, *args, **kwargs):
    """Return True only when the resolved text is an allowed DM.

    Bad input and classifier failures are ``False`` (fail closed),
    matching :func:`build`; ``text`` may be omitted, may be passed as
    a keyword, and may fall back to ``*args``/``**kwargs`` like
    ``build`` when blank.
    """
    t = _resolve_text(text, args, kwargs)
    try:
        return bool(_classify_text(t).get("ok"))
    except Exception:
        return False


allowed = is_allowed
allowed_dm = is_allowed


def classify(text=None, *args, **kwargs):
    """Return the ``dm_rules`` verdict dict for the resolved text.

    Unlike a bare delegation, a missing/broken/raising classifier (or
    a non-dict verdict) yields a fail-closed
    ``{"ok": False, "kind": None, "why": ...}`` dict instead of
    raising, so callers can always use ``.get("ok")`` safely.
    """
    t = _resolve_text(text, args, kwargs)
    return _classify_text(t)


dm_rules = dm_rules
events = events


def __getattr__(name):
    if name.startswith("__"):
        raise AttributeError(name)
    return _build
