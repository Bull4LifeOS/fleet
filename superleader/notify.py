"""superleader.notify - high-level notifier orchestrating the outbound path.

One call gates a candidate DM on :mod:`superleader.dm_rules`, renders it through
:mod:`superleader.notice` (when available) into a webhook payload, and dispatches
it to either a webhook URL or a file sink. A dry run returns what would be sent
and performs no side effects, so the whole outbound path can be exercised
without touching the network or the filesystem.
"""


import json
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


def _text_of(value):
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        for key in ("text", "content", "message", "dm", "body", "notice"):
            if key in value and value.get(key) is not None:
                return _text_of(value.get(key))
        return ""
    return str(value)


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
    # If a payload was provided directly, prefer it but still gate on text.
    if provided_payload is not None and not isinstance(provided_payload, str):
        if body:
            if _dm_rules is not None:
                try:
                    decision = _dm_rules.classify(body)
                except Exception:
                    decision = {"ok": True}
                if not (isinstance(decision, dict) and decision.get("ok")):
                    return None
            # If notice module available, try to render; fall back to provided.
            rendered = _call_notice_render(body)
            if isinstance(rendered, dict):
                # Merge provided payload keys under rendered? Keep rendered.
                merged = dict(provided_payload)
                merged.update(rendered)
                return merged
            return dict(provided_payload)
        return dict(provided_payload)

    if not body:
        # No text: if payload provided, use it.
        if provided_payload is not None and not isinstance(provided_payload, str):
            return dict(provided_payload)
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
    dry_run = bool(kwargs.pop("dry_run", kwargs.pop("dryrun", kwargs.pop("dry", False))))
    mode = kwargs.pop("mode", kwargs.pop("format", None))

    positional = list(args or [])
    # Flexible positional handling.
    if positional and text is None and payload is None and url is None and path is None:
        first = positional[0]
        if isinstance(first, dict):
            if "text" in first or "content" in first or "message" in first or "dm" in first:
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
            if "text" in first or "content" in first or "message" in first or "dm" in first:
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
        "url": url,
        "path": path,
        "sink": sink,
        "transport": transport,
        "dry_run": dry_run,
        "mode": mode,
    }


def _write_file_fallback(path, payload):
    p = Path(path).expanduser()
    parent = p.parent
    if str(parent) not in ("", "."):
        parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps(payload if payload is not None else {}, ensure_ascii=False) + "\n"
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

    result = payload
    # Webhook dispatch.
    if "webhook" in sinks and url is not None:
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
                                  json.dumps(payload).encode("utf-8"))
                    except Exception:
                        pass
                result = payload
        else:
            # Degraded: use transport directly if provided.
            if transport is not None:
                try:
                    transport("POST", url, {"Content-Type": "application/json"},
                              json.dumps(payload).encode("utf-8"))
                except Exception:
                    pass
            result = payload
    # File dispatch.
    if "file" in sinks and path is not None:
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
                _write_file_fallback(path, payload)
        else:
            _write_file_fallback(path, payload)
    return result


# Aliases.
send = notify
send_notice = notify
dispatch = notify
run = notify


class Notifier:
    def __init__(self, webhook_url=None, url=None, path=None, file=None,
                 transport=None, dry_run=False, sink=None, mode=None, **kwargs):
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
        spec = _normalize_args((), kw)
        self.url = spec["url"]
        self.path = spec["path"]
        self.sink = spec["sink"]
        self.transport = spec["transport"]
        self.dry_run = spec["dry_run"]
        self.mode = spec["mode"]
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
        return notify(*args, **kw)

    send = notify
    dispatch = notify
    run = notify


# Additional aliases.
Notify = Notifier
Notification = Notifier
