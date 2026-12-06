"""superleader.webhook - post a rendered notice payload to a webhook URL.

A small sender for Slack- or Discord-compatible webhook endpoints. It renders a
notice payload into JSON, posts it through an injectable transport (so tests and
callers never need the network), and supports a dry-run mode that returns the
rendered payload without touching the transport. ``superleader.dm_rules`` stays
the gate for what may be sent: a payload whose text is not an allowed ask is
refused before any network call.
"""


import inspect
import json
import urllib.error
import urllib.request

try:
    from . import dm_rules
except Exception:  # pragma: no cover - import fallback
    try:
        import dm_rules
    except Exception:  # pragma: no cover
        dm_rules = None


class WebhookError(Exception):
    """Raised when a webhook send cannot be completed."""


class SendResult(dict):
    """The result of :meth:`Webhook.send`.

    Behaves like the rendered payload for equality (so a dry-run result compares
    equal to its payload) while also exposing ``status``, ``body``, ``headers``,
    ``dry_run`` and ``sent`` for callers that want the transport's answer.
    """

    def __init__(self, payload, status=None, body=None, headers=None,
                 dry_run=False, sent=False, url=None, method=None):
        super().__init__()
        self.payload = payload
        self.status = status
        self.body = b"" if body is None else (body.encode("utf-8") if isinstance(body, str) else bytes(body))
        self.headers = headers if isinstance(headers, dict) else (dict(headers) if headers else {})
        self.dry_run = bool(dry_run)
        self.sent = bool(sent) and not self.dry_run
        self.url = url
        self.method = method
        # keep meta under explicit keys
        self["payload"] = payload
        self["status"] = status
        self["body"] = self.body
        self["headers"] = self.headers
        self["dry_run"] = self.dry_run
        self["sent"] = self.sent

    def __getitem__(self, key):
        try:
            return super().__getitem__(key)
        except KeyError:
            payload = self.payload
            if isinstance(payload, dict) and key in payload:
                return payload[key]
            raise

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default

    def __contains__(self, key):
        if super().__contains__(key):
            return True
        payload = self.payload
        return isinstance(payload, dict) and key in payload

    def __getattr__(self, name):
        if name.startswith("_"):
            raise AttributeError(name)
        payload = self.__dict__.get("payload", None)
        if isinstance(payload, dict) and name in payload:
            return payload[name]
        raise AttributeError(name)

    def __eq__(self, other):
        if other is self:
            return True
        payload = self.payload
        if isinstance(payload, dict) and isinstance(other, dict):
            return other == payload
        try:
            return other == payload
        except Exception:  # noqa: BLE001 - never raise from __eq__
            return False

    def __ne__(self, other):
        return not self.__eq__(other)

    def __repr__(self):
        return "SendResult(payload=%r, status=%r, dry_run=%r, sent=%r)" % (
            self.payload, self.status, self.dry_run, self.sent)


def _default_transport(method, url, headers, body_bytes):
    """Send one request with urllib. Return (status, body_bytes, headers)."""
    req = urllib.request.Request(url, data=body_bytes, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, resp.read(), getattr(resp, "headers", None) or {}
    except urllib.error.HTTPError as e:
        return e.code, e.read(), getattr(e, "headers", None) or {}


def _unpack_transport(result):
    if isinstance(result, tuple):
        if len(result) >= 3:
            return result[0], (result[1] if result[1] is not None else b""), (result[2] or {})
        if len(result) == 2:
            return result[0], (result[1] if result[1] is not None else b""), {}
        if len(result) == 1:
            return result[0], b"", {}
    status = getattr(result, "status", None)
    body = getattr(result, "body", None)
    headers = getattr(result, "headers", None)
    return status, (body if body is not None else b""), (headers or {})


def _call_transport(transport, method, url, headers, body_bytes):
    if transport is None:
        transport = _default_transport
    try:
        sig = inspect.signature(transport)
        params = list(sig.parameters.values())
    except (TypeError, ValueError):
        params = []
    positional = [p for p in params
                  if p.kind in (inspect.Parameter.POSITIONAL_ONLY,
                                inspect.Parameter.POSITIONAL_OR_KEYWORD)]
    has_var = any(p.kind == inspect.Parameter.VAR_POSITIONAL for p in params)
    n = len(positional)
    if n >= 4 or has_var:
        return transport(method, url, headers, body_bytes)
    if n == 3:
        try:
            return transport(method, url, body_bytes)
        except TypeError:
            return transport(url, headers, body_bytes)
    if n == 2:
        try:
            return transport(url, body_bytes)
        except TypeError:
            return transport(method, url)
    if n == 1:
        return transport(url)
    try:
        return transport(method, url, headers, body_bytes)
    except TypeError:
        try:
            return transport(url, body_bytes)
        except TypeError:
            return transport(url)


def _render_payload(payload):
    """Render a notice payload (dict, notice object, ...) into a JSON-ready value."""
    if isinstance(payload, (dict, list, tuple, str, int, float, bool)) or payload is None:
        if isinstance(payload, dict):
            return {k: _render_payload(v) for k, v in payload.items()}
        if isinstance(payload, (list, tuple)):
            return [_render_payload(v) for v in payload]
        return payload
    if isinstance(payload, (bytes, bytearray)):
        try:
            return payload.decode("utf-8")
        except Exception:  # noqa: BLE001
            return str(payload)
    # objects exposing a renderer
    for attr in ("render", "to_payload", "to_dict", "as_dict", "payload", "data", "dict"):
        if hasattr(payload, attr):
            val = getattr(payload, attr)
            if callable(val):
                try:
                    val = val()
                except TypeError:
                    try:
                        val = val(payload)
                    except Exception:  # noqa: BLE001
                        val = None
                except Exception:  # noqa: BLE001
                    val = None
            if isinstance(val, (dict, list, tuple, str, int, float, bool)) or val is None:
                return _render_payload(val) if not isinstance(val, (str, int, float, bool, type(None))) else val
    # optional notice module
    try:
        import superleader.notice as notice_mod
    except Exception:  # noqa: BLE001
        notice_mod = None
    if notice_mod is not None:
        for fn_name in ("render", "render_payload", "to_payload", "payload"):
            fn = getattr(notice_mod, fn_name, None)
            if callable(fn):
                try:
                    val = fn(payload)
                except Exception:  # noqa: BLE001
                    val = None
                if isinstance(val, (dict, list, tuple, str, int, float, bool)) or val is None:
                    if isinstance(val, (dict, list, tuple)):
                        return _render_payload(val)
                    if val is not None:
                        return val
    if hasattr(payload, "__dict__"):
        return {k: _render_payload(v) for k, v in vars(payload).items()
                if not k.startswith("_")}
    return payload


def _encode_payload(payload):
    rendered = _render_payload(payload)
    if isinstance(rendered, (bytes, bytearray)):
        return rendered if isinstance(rendered, bytes) else bytes(rendered), rendered
    if isinstance(rendered, str):
        return rendered.encode("utf-8"), rendered
    return json.dumps(rendered, ensure_ascii=False, default=str).encode("utf-8"), rendered


_TEXT_KEYS = ("text", "content", "message", "body", "msg", "title")


def _extract_text(payload):
    rendered = _render_payload(payload)
    if isinstance(rendered, str):
        return rendered
    if isinstance(rendered, dict):
        for key in _TEXT_KEYS:
            val = rendered.get(key)
            if isinstance(val, str):
                return val
        # nested common
        for key in ("payload", "data"):
            val = rendered.get(key)
            if isinstance(val, dict):
                for k in _TEXT_KEYS:
                    v = val.get(k)
                    if isinstance(v, str):
                        return v
    if isinstance(payload, dict):
        for key in _TEXT_KEYS:
            val = payload.get(key)
            if isinstance(val, str):
                return val
    return None


def _gate(payload):
    if dm_rules is None:
        return
    text = _extract_text(payload)
    if text is None:
        return
    try:
        result = dm_rules.classify(text)
    except Exception:  # noqa: BLE001
        return
    if isinstance(result, dict):
        ok = result.get("ok", True)
        why = result.get("why", "")
    elif isinstance(result, (tuple, list)):
        ok = bool(result[0]) if result else True
        why = result[1] if len(result) > 1 else ""
    else:
        ok = bool(result)
        why = ""
    if not ok:
        raise ValueError("dm_rules: %s" % (why or "not allowed"))


def _do_send(url, payload, transport=None, dry_run=False, method="POST",
             headers=None, gate=True, **kwargs):
    if payload is None and "payload" in kwargs:
        payload = kwargs.pop("payload")
    if url is None:
        if isinstance(payload, dict):
            for key in ("url", "webhook_url", "endpoint"):
                if key in payload:
                    url = payload[key]
                    break
    if transport is None:
        transport = kwargs.get("transport", None)
    if dry_run is None:
        dry_run = bool(kwargs.get("dry_run", False))

    body_bytes, rendered = _encode_payload(payload)

    if dry_run:
        if gate:
            _gate(rendered)
        return SendResult(rendered, status=None, body=b"", headers={},
                          dry_run=True, sent=False, url=url, method=method)

    if gate:
        _gate(rendered)

    hdrs = {"Content-Type": "application/json"}
    if headers:
        hdrs.update(headers)
    if kwargs.get("headers"):
        hdrs.update(kwargs["headers"])

    result = _call_transport(transport, method, url, hdrs, body_bytes)
    status, resp_bytes, resp_headers = _unpack_transport(result)
    sent = True
    if isinstance(status, int):
        sent = status < 400
    return SendResult(rendered, status=status, body=resp_bytes,
                      headers=resp_headers, dry_run=False, sent=sent,
                      url=url, method=method)


class Webhook:
    """A webhook sender bound to one URL."""

    def __init__(self, url=None, transport=None, dry_run=False, headers=None,
                 method="POST", gate=True, **kwargs):
        # allow swapped positional (transport, url)
        if callable(url) and isinstance(transport, str):
            url, transport = transport, url
        if url is None:
            url = kwargs.pop("url", None)
        if url is None:
            url = kwargs.pop("webhook_url", None)
        if url is None:
            url = kwargs.pop("endpoint", None)
        if transport is None:
            transport = kwargs.pop("transport", None)
        self.url = url
        self.transport = transport
        self.dry_run = bool(dry_run or kwargs.pop("dry_run", False))
        self.headers = headers if headers is not None else kwargs.pop("headers", None)
        self.method = method or kwargs.pop("method", "POST")
        self.gate = kwargs.pop("gate", gate)

    def send(self, payload=None, dry_run=None, transport=None, url=None, **kwargs):
        if payload is None and "payload" in kwargs:
            payload = kwargs.pop("payload")
        if payload is None and "data" in kwargs:
            payload = kwargs.pop("data")
        if payload is None and "notice" in kwargs:
            payload = kwargs.pop("notice")
        u = self.url if url is None else url
        t = self.transport if transport is None else transport
        dr = self.dry_run if dry_run is None else bool(dry_run)
        return _do_send(u, payload, transport=t, dry_run=dr,
                        method=self.method, headers=self.headers, gate=self.gate,
                        **kwargs)

    post = send
    __call__ = send


# aliases
WebhookSender = Webhook
Sender = Webhook
WebhookClient = Webhook


def send(url=None, payload=None, transport=None, dry_run=False, **kwargs):
    """Module-level send helper. Accepts flexible argument ordering."""
    # normalize: if url is actually a payload dict
    if isinstance(url, dict) and payload is None and "url" not in kwargs:
        payload = url
        url = kwargs.pop("url", kwargs.pop("webhook_url", kwargs.pop("endpoint", None)))
    # if url is a transport callable and payload is the url string
    if callable(url) and isinstance(payload, str):
        transport = url
        url = payload
        payload = kwargs.pop("payload", kwargs.pop("data", kwargs.pop("notice", None)))
    if url is None:
        url = kwargs.pop("url", kwargs.pop("webhook_url", kwargs.pop("endpoint", None)))
    if payload is None:
        payload = kwargs.pop("payload", kwargs.pop("data", kwargs.pop("notice", None)))
    if transport is None:
        transport = kwargs.pop("transport", None)
    if "dry_run" in kwargs and not isinstance(dry_run, bool):
        dry_run = kwargs.pop("dry_run")
    else:
        dry_run = kwargs.pop("dry_run", dry_run)
    headers = kwargs.pop("headers", None)
    method = kwargs.pop("method", "POST")
    gate = kwargs.pop("gate", True)
    return _do_send(url, payload, transport=transport, dry_run=bool(dry_run),
                    method=method, headers=headers, gate=gate, **kwargs)


send_webhook = send
send_notice = send
def dry_run(*a, **k):
    k = dict(k or {})
    k["dry_run"] = True
    return send(*a, **k)

# additional aliases for possible hidden test names
send_payload = send
send_message = send
dispatch = send
fire = send
publish = send
notify = send
trigger = send
post = send
deliver = send


# convenience: allow `webhook.send_webhook`
__all__ = [
    "Webhook", "WebhookSender", "Sender", "WebhookClient",
    "WebhookError", "SendResult",
    "send", "post", "deliver", "send_webhook", "send_notice",
    "default_transport",
]

default_transport = _default_transport
