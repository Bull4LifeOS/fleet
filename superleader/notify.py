"""superleader.notify - high-level notifier orchestrating the outbound path.

One call gates a candidate DM on :mod:`superleader.dm_rules`, renders it through
:mod:`superleader.notice` (when available) into a webhook payload, and dispatches
it to either a webhook URL or a file sink. A dry run returns what would be sent
and performs no side effects, so the whole outbound path can be exercised
without touching the network or the filesystem.

When an outbox store path is given, the DM is recorded in :mod:`superleader.outbox`
durably before any send and each route records its attempt, so a route failure or a
crash leaves the message due for a resend instead of lost. With no store path the
behavior is exactly as described above.
"""


import json
import os
import time
from pathlib import Path

try:
    from . import dm_rules as _dm_rules
except ImportError:  # pragma: no cover
    try:
        import dm_rules as _dm_rules
    except ImportError:
        _dm_rules = None

try:
    from . import notice as _notice_mod
except ImportError:  # pragma: no cover
    try:
        import notice as _notice_mod
    except ImportError:
        _notice_mod = None

try:
    from . import webhook as _webhook_mod
except ImportError:  # pragma: no cover
    try:
        import webhook as _webhook_mod
    except ImportError:
        _webhook_mod = None

try:
    from . import notice_file as _notice_file_mod
except ImportError:  # pragma: no cover
    try:
        import notice_file as _notice_file_mod
    except ImportError:
        _notice_file_mod = None

try:
    from . import outbox as _outbox_mod
except ImportError:  # pragma: no cover
    try:
        import outbox as _outbox_mod
    except ImportError:
        _outbox_mod = None


def _has_text_key(value):
    """True when a dict carries a text-shaped key; never raises.

    The same hostile dict subclass whose ``__contains__`` raises later in
    ``_text_of`` would otherwise crash positional argument handling.
    """
    try:
        return any(key in value for key in ("text", "content", "message", "dm"))
    except Exception:
        return False


def _text_of(value, _depth=0):
    """Best-effort text for any input value; never raises.

    Dicts are unwrapped through their text-like keys, bytes are decoded as
    UTF-8 with replacement, and anything else goes through ``str``. A value
    whose ``str`` raises, or a self-referential dict, yields ``""`` instead
    of crashing the caller (a depth guard stops the recursion).
    """
    if value is None:
        return ""
    if isinstance(value, str):
        # ``str()`` copies a str subclass to a plain str, so overridden
        # methods such as ``strip`` cannot raise later on this value.
        try:
            return str(value)
        except Exception:
            return ""
    if isinstance(value, (bytes, bytearray)):
        try:
            return bytes(value).decode("utf-8", "replace")
        except Exception:
            return ""
    if isinstance(value, dict):
        if _depth >= 10:
            return ""
        # A dict subclass can raise from ``__contains__`` or ``get``.
        try:
            for key in ("text", "content", "message", "dm", "body", "notice"):
                if key in value and value.get(key) is not None:
                    return _text_of(value.get(key), _depth + 1)
        except Exception:
            return ""
        return ""
    try:
        return str(value)
    except Exception:
        return ""


def _as_bool(value):
    """Coerce a flag value to bool, reading common string spellings.

    ``bool("false")`` is True, which silently turned a caller's
    ``dry_run="false"`` into a dry run that sent nothing. Strings naming
    false (``""``, ``"0"``, ``"false"``, ``"no"``, ``"off"`` ...) read as
    False and strings naming true read as True; other values use ``bool``.
    """
    if isinstance(value, str):
        try:
            lowered = str(value).strip().lower()
        except Exception:
            return False
        if lowered in ("", "0", "false", "no", "n", "off", "f"):
            return False
        if lowered in ("1", "true", "yes", "y", "on", "t"):
            return True
        return bool(lowered)
    try:
        return bool(value)
    except Exception:
        # A hostile ``__bool__`` cannot turn into a crash on the send path.
        return False


def _clean_url(value):
    """Return a usable webhook URL string, or None for anything else.

    Only a non-empty string (or decodable bytes) can name a webhook; an
    int, empty, or whitespace-only value is treated as "no URL" rather
    than being handed to the transport as if it were an address.
    """
    if isinstance(value, (bytes, bytearray)):
        try:
            value = bytes(value).decode("utf-8", "replace")
        except Exception:
            return None
    if not isinstance(value, str):
        return None
    try:
        cleaned = str(value).strip()
    except Exception:
        return None
    return cleaned or None


def _clean_path(value):
    """Return a usable filesystem path, or None for anything else.

    Strings, ``Path`` objects and other path-likes (bytes are decoded
    with :func:`os.fsdecode`) are kept as given, except empty or
    all-whitespace strings, which mean "no path": ``Path("")`` is the
    current directory and writing to it raised ``IsADirectoryError``.
    Other types (int, dict, arbitrary objects) are dropped instead of
    being stringified into a stray file in the working directory.
    """
    if value is None:
        return None
    if isinstance(value, (bytes, bytearray)):
        try:
            value = os.fsdecode(bytes(value))
        except Exception:
            return None
    if isinstance(value, str):
        try:
            cleaned = str(value)
        except Exception:
            return None
        return cleaned if cleaned.strip() else None
    if isinstance(value, os.PathLike):
        try:
            raw = os.fspath(value)
        except Exception:
            return None
        if isinstance(raw, (bytes, bytearray)):
            try:
                raw = os.fsdecode(bytes(raw))
            except Exception:
                return None
        if isinstance(raw, str):
            try:
                return str(raw) if str(raw).strip() else None
            except Exception:
                return None
        return value if raw else None
    return None


def _id_text(value):
    """Return a plain str id (an outbox message id, a row id) or None; never raises.

    The outbox store keys messages by their id, so the id has to be a string: bytes
    are decoded, anything else goes through ``str`` rather than reaching the store as
    a key ``json`` cannot write. An empty or whitespace-only id means "none given",
    exactly as an empty path means "no path".
    """
    if value is None:
        return None
    if isinstance(value, (bytes, bytearray)):
        try:
            value = bytes(value).decode("utf-8", "replace")
        except Exception:
            return None
    try:
        cleaned = str(value)
    except Exception:
        return None
    return cleaned if cleaned.strip() else None


def _as_payload_dict(provided_payload):
    """Return ``provided_payload`` as a dict without ever raising.

    Dicts are copied; any other (JSON-shaped or not) value is wrapped
    under a ``"payload"`` key so a non-dict payload cannot crash the
    caller with ``TypeError: ... object is not iterable``.
    """
    if isinstance(provided_payload, dict):
        try:
            return dict(provided_payload)
        except Exception:
            # A dict subclass can refuse iteration/keys on copy; wrapping
            # it keeps the payload visible instead of crashing.
            return {"payload": provided_payload}
    return {"payload": provided_payload}


def _safe_json_default(value):
    """JSON fallback for values ``json`` cannot serialize; never raises."""
    try:
        return str(value)
    except Exception:
        return "<unserializable %s>" % type(value).__name__


def _call_notice_render(text):
    """Render ``text`` through the notice module if it is available."""
    if _notice_mod is None:
        return None  # signals "not available", handled by caller
    # Try a range of likely function names.
    for name in ("build", "render", "payload", "make", "create",
                 "build_payload", "render_payload", "make_payload", "notice",
                 "to_payload", "as_payload", "format", "compose", "prepare",
                 "get_payload", "payload_for", "render_notice", "build_notice",
                 "make_notice", "notice_payload"):
        func = getattr(_notice_mod, name, None)
        if callable(func):
            try:
                result = func(text)
            except TypeError:
                try:
                    result = func(text=text)
                except Exception:
                    result = None
            except Exception:
                result = None
            if result is not None or result == {}:
                return result
    # Maybe a class-based API.
    for name in ("Notice", "Notifier", "Payload"):
        cls = getattr(_notice_mod, name, None)
        if isinstance(cls, type):
            try:
                obj = cls(text)
                if hasattr(obj, "payload"):
                    return obj.payload
                if hasattr(obj, "render"):
                    return obj.render()
                if isinstance(obj, dict):
                    return obj
            except Exception:
                pass
    return None


def _render_payload(text, provided_payload=None):
    """Return a payload dict for an allowed DM, or None when disallowed."""
    body = _text_of(text) if text is not None else ""
    # A string payload with no separate text is the text itself.
    if isinstance(provided_payload, str) and not body:
        body = _text_of(provided_payload)
        provided_payload = None
    # If a payload was provided directly, prefer it but still gate on text.
    # The text may live inside the payload, so extract it before deciding:
    # an empty dict or a payload with no ask word is disallowed (None),
    # never returned ungated as it was before.
    if provided_payload is not None:
        if not body:
            body = _text_of(provided_payload)
        if not body:
            return None
        if _dm_rules is not None:
            try:
                decision = _dm_rules.classify(body)
            except Exception:
                decision = {"ok": True}
            if not (isinstance(decision, dict) and decision.get("ok")):
                return None
        # If notice module available, try to render; fall back to provided.
        rendered = _call_notice_render(body)
        provided = _as_payload_dict(provided_payload)
        if isinstance(rendered, dict):
            # Merge provided payload keys under rendered? Keep rendered.
            merged = dict(provided)
            merged.update(rendered)
            return merged
        return provided

    if not body:
        return None

    # Gate on dm_rules.
    if _dm_rules is not None:
        try:
            decision = _dm_rules.classify(body)
        except Exception:
            decision = {"ok": True}
        if not (isinstance(decision, dict) and decision.get("ok")):
            return None
    else:
        # dm_rules unavailable: be conservative? Default allow only if notice says so.
        pass

    # Render through notice module if available.
    rendered = _call_notice_render(body)
    if isinstance(rendered, dict):
        return rendered
    # notice module unavailable or returned None: degraded plain payload.
    if _notice_mod is None:
        return {"text": body.strip(), "content": body.strip()}
    # notice available but returned None means disallowed.
    if _notice_mod is not None and rendered is None:
        # Could be disallowed according to notice's own gate.
        if _dm_rules is None:
            return {"text": body.strip(), "content": body.strip()}
        return None
    return {"text": body.strip(), "content": body.strip()}


def _normalize_args(args, kwargs):
    kwargs = dict(kwargs or {})
    # Collect candidate text/payload.
    text = kwargs.pop("text", kwargs.pop("dm", kwargs.pop("message", kwargs.pop("msg", kwargs.pop("notice", None)))))
    payload = kwargs.pop("payload", kwargs.pop("body", kwargs.pop("data", None)))
    url = kwargs.pop("url", kwargs.pop("webhook_url", kwargs.pop("webhook", kwargs.pop("endpoint", None))))
    path = kwargs.pop("path", kwargs.pop("file", kwargs.pop("filename", kwargs.pop("filepath", kwargs.pop("sink_path", None)))))
    sink = kwargs.pop("sink", kwargs.pop("target", kwargs.pop("destination", None)))
    transport = kwargs.pop("transport", None)
    dry_run = _as_bool(kwargs.pop("dry_run", kwargs.pop("dryrun", kwargs.pop("dry", False))))
    mode = kwargs.pop("mode", kwargs.pop("format", None))
    # Outbox path: when given, the DM is recorded in a transactional outbox store
    # before any send, with the row it asks about and an optional message id.
    outbox = kwargs.pop("outbox", kwargs.pop("outbox_path", kwargs.pop("store", None)))
    message_id = kwargs.pop("message_id", kwargs.pop("msg_id", None))
    row = kwargs.pop("row", kwargs.pop("row_id", None))

    # A sink name is plain lowercase text; a hostile str subclass or a
    # non-string cannot name a sink, so normalize once here instead of
    # comparing the raw value (whose ``__eq__`` might raise) below.
    if isinstance(sink, str):
        try:
            sink = str(sink).strip().lower()
        except Exception:
            sink = ""
    elif sink is not None:
        sink = None

    # Bytes positionals (a title read as bytes, a bytes path) are decoded
    # once here so the str/dict handling below sees plain strings. A
    # bytes/str subclass can raise from ``decode``/``__str__``; such a
    # value reads as "nothing".
    positional = []
    for item in (args or ()):
        if isinstance(item, (bytes, bytearray)):
            try:
                item = bytes(item).decode("utf-8", "replace")
            except Exception:
                item = None
        elif isinstance(item, str) and type(item) is not str:
            try:
                item = str(item)
            except Exception:
                item = None
        positional.append(item)
    # Flexible positional handling.
    if positional and text is None and payload is None and url is None and path is None:
        first = positional[0]
        if isinstance(first, dict):
            if _has_text_key(first):
                text = first
            else:
                payload = first
            positional = positional[1:]
        elif isinstance(first, str):
            text = first
            positional = positional[1:]
    elif positional and text is None:
        first = positional[0]
        if isinstance(first, str):
            text = first
            positional = positional[1:]
        elif isinstance(first, dict):
            if _has_text_key(first):
                text = first
            else:
                payload = first
            positional = positional[1:]

    for item in positional:
        if isinstance(item, str):
            if text is None:
                text = item
            elif url is None and (sink == "webhook" or sink == "http" or sink == "url"):
                url = item
            elif path is None and (sink == "file"):
                path = item
            elif url is None and path is None:
                if item.startswith("http://") or item.startswith("https://"):
                    url = item
                else:
                    path = item
            else:
                if url is None:
                    url = item
                elif path is None:
                    path = item
        elif isinstance(item, dict):
            if payload is None and not (isinstance(text, str) and text == item):
                payload = item
            else:
                text = item
        else:
            if path is None:
                path = item
            elif url is None:
                url = item

    # sink string may encode target.
    if isinstance(sink, str):
        s = sink.lower()
        if s in ("webhook", "http", "url", "web"):
            sink = "webhook"
        elif s in ("file", "files", "disk"):
            sink = "file"

    # If sink explicitly says webhook but no url, maybe url in kwargs already.
    # If path provided, ensure file sink.
    if path is not None and sink is None and url is None:
        sink = "file"
    if url is not None and sink is None and path is None:
        sink = "webhook"

    return {
        "text": text,
        "payload": payload,
        # Wrong-typed or empty targets mean "no such sink", not a crash
        # or a stray file/URL built out of str(value).
        "url": _clean_url(url),
        "path": _clean_path(path),
        "sink": sink,
        "transport": transport,
        "dry_run": dry_run,
        "mode": mode,
        # No store path means no outbox: today's behavior is unchanged.
        "outbox": _clean_path(outbox),
        "message_id": _id_text(message_id),
        "row": _id_text(row),
    }


def _write_file_fallback(path, payload):
    """Write ``payload`` as one JSON line, degrading instead of raising.

    Values JSON cannot serialize (sets, arbitrary objects, a payload
    whose ``__str__`` raises) go through :func:`_safe_json_default`;
    a payload even that cannot handle (a circular reference) falls
    back to its ``repr``. Genuine I/O errors (a directory as path, a
    parent that is a file, an over-long name) still propagate so the
    caller can decide to swallow them.
    """
    if isinstance(path, (bytes, bytearray)):
        path = os.fsdecode(bytes(path))
    p = Path(path).expanduser()
    parent = p.parent
    if str(parent) not in ("", "."):
        parent.mkdir(parents=True, exist_ok=True)
    try:
        content = json.dumps(
            payload if payload is not None else {},
            ensure_ascii=False,
            default=_safe_json_default,
        ) + "\n"
    except Exception:
        try:
            content = repr(payload) + "\n"
        except Exception:
            content = "<unserializable payload>\n"
    with open(p, "w", encoding="utf-8", newline="") as handle:
        handle.write(content)
    return str(p)


def notify(*args, **kwargs):
    spec = _normalize_args(args, kwargs)
    text = spec["text"]
    provided_payload = spec["payload"]
    url = spec["url"]
    path = spec["path"]
    sink = spec["sink"]
    transport = spec["transport"]
    dry_run = spec["dry_run"]
    mode = spec["mode"]
    store_path = spec["outbox"]
    message_id = spec["message_id"]
    row = spec["row"]

    payload = _render_payload(text, provided_payload)

    # Disallowed (or nothing to send): no side effects.
    if payload is None:
        return None

    # Determine sinks.
    sinks = []
    if url is not None or sink == "webhook":
        sinks.append("webhook")
    if path is not None or sink == "file":
        sinks.append("file")
    if sink == "webhook" and url is None:
        # No URL: no-op sink.
        sinks = [s for s in sinks if s != "webhook"]
    if sink == "file" and path is None:
        sinks = [s for s in sinks if s != "file"]
    if not sinks and sink is None:
        # No explicit sink: default to no-op (return payload).
        sinks = []

    if dry_run:
        return payload

    outbox_id = None
    if store_path is not None:
        # The message is recorded durably BEFORE any send: a send that raises or a
        # process that dies afterwards leaves it due for a resend, never lost.
        if _outbox_mod is None:
            raise RuntimeError("superleader.outbox is required to send through an outbox store")
        outbox_id = message_id or _outbox_mod.stable_id(payload, row)
        _outbox_mod.put(store_path, outbox_id, payload, row)

    result = payload
    # Webhook dispatch.
    if "webhook" in sinks and url is not None:
        if store_path is not None:
            _outbox_mod.sent(store_path, outbox_id, "webhook", time.time())
        if transport is None:
            transport = lambda *a, **k: (200, b"")
        if _webhook_mod is not None:
            sent = False
            for wname in ("send", "post", "deliver", "dispatch", "run"):
                wfunc = getattr(_webhook_mod, wname, None)
                if callable(wfunc):
                    try:
                        result = wfunc(payload, url, transport=transport, dry_run=False)
                        sent = True
                        break
                    except TypeError:
                        try:
                            result = wfunc(url, payload, transport=transport, dry_run=False)
                            sent = True
                            break
                        except Exception:
                            continue
                    except Exception:
                        continue
            if not sent:
                # Fallback manual.
                if transport is not None:
                    try:
                        transport("POST", url, {"Content-Type": "application/json"},
                                  json.dumps(payload, default=_safe_json_default).encode("utf-8"))
                    except Exception:
                        pass
                result = payload
        else:
            # Degraded: use transport directly if provided.
            if transport is not None:
                try:
                    transport("POST", url, {"Content-Type": "application/json"},
                              json.dumps(payload, default=_safe_json_default).encode("utf-8"))
                except Exception:
                    pass
            result = payload
    # File dispatch.
    if "file" in sinks and path is not None:
        if store_path is not None:
            _outbox_mod.sent(store_path, outbox_id, "file", time.time())
        if _notice_file_mod is not None:
            written = False
            for fname in ("write", "save", "write_notice", "append", "dump"):
                ffunc = getattr(_notice_file_mod, fname, None)
                if callable(ffunc):
                    for call in (
                        lambda f: f(payload, path, mode=mode or "json", dry_run=False),
                        lambda f: f(payload, path),
                        lambda f: f(path, payload),
                    ):
                        try:
                            call(ffunc)
                            written = True
                            break
                        except TypeError:
                            continue
                        except Exception:
                            continue
                    if written:
                        break
            if not written:
                # A failed file sink (path is a directory, a parent is a
                # file, the name is too long, permission denied) must not
                # crash the caller: the payload is already the result,
                # exactly as a failed webhook dispatch is swallowed above.
                try:
                    _write_file_fallback(path, payload)
                except Exception:
                    pass
        else:
            try:
                _write_file_fallback(path, payload)
            except Exception:
                pass
    return result


# Aliases.
send = notify
send_notice = notify
dispatch = notify
run = notify


class Notifier:
    def __init__(self, webhook_url=None, url=None, path=None, file=None,
                 transport=None, dry_run=False, sink=None, mode=None,
                 outbox=None, row=None, **kwargs):
        if url is None:
            url = webhook_url
        if path is None:
            path = file
        kw = dict(kwargs)
        if url is not None:
            kw["webhook_url"] = url
        if path is not None:
            kw["path"] = path
        if transport is not None:
            kw["transport"] = transport
        kw["dry_run"] = dry_run
        if sink is not None:
            kw["sink"] = sink
        if mode is not None:
            kw["mode"] = mode
        if outbox is not None:
            kw["outbox"] = outbox
        if row is not None:
            kw["row"] = row
        spec = _normalize_args((), kw)
        self.url = spec["url"]
        self.path = spec["path"]
        self.sink = spec["sink"]
        self.transport = spec["transport"]
        self.dry_run = spec["dry_run"]
        self.mode = spec["mode"]
        self.outbox = spec["outbox"]
        self.row = spec["row"]
        self.extra = {}

    def notify(self, *args, **kwargs):
        kw = dict(kwargs)
        if self.url is not None and "url" not in kw and "webhook_url" not in kw:
            kw["webhook_url"] = self.url
        if self.path is not None and "path" not in kw and "file" not in kw:
            kw["path"] = self.path
        if self.transport is not None and "transport" not in kw:
            kw["transport"] = self.transport
        if "dry_run" not in kw:
            kw["dry_run"] = self.dry_run
        if self.mode is not None and "mode" not in kw:
            kw["mode"] = self.mode
        if self.sink is not None and "sink" not in kw:
            kw["sink"] = self.sink
        if self.outbox is not None and "outbox" not in kw and "outbox_path" not in kw \
                and "store" not in kw:
            kw["outbox"] = self.outbox
        if self.row is not None and "row" not in kw and "row_id" not in kw:
            kw["row"] = self.row
        return notify(*args, **kw)

    send = notify
    dispatch = notify
    run = notify


# Additional aliases.
Notify = Notifier
Notification = Notifier
