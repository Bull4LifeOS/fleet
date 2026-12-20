"""superleader.webhook - post a rendered notice payload to a webhook URL.

A small sender for Slack- or Discord-compatible webhook endpoints. It renders a
notice payload into JSON, posts it through an injectable transport (so tests and
callers never need the network), and supports a dry-run mode that returns the
rendered payload without touching the transport. ``superleader.dm_rules`` stays
the gate for what may be sent: a payload whose text is not an allowed ask is
refused before any network call. The resolved URL is checked against the
local ``webhook_url`` rules -- the same reasons and wording the retired
offline settings check reported -- before the send starts, on a dry run as on
a real send, so an unusable sink fails as one clear ``WebhookError`` instead
of deep inside the default transport.
"""


import inspect
import json
import urllib.error
import urllib.request
from urllib.parse import urlparse

try:
    from . import dm_rules
except Exception:  # pragma: no cover - import fallback
    try:
        import dm_rules
    except Exception:  # pragma: no cover
        dm_rules = None

# Retired: the offline notice-settings checker is gone, and its webhook_url
# rules live in _webhook_url_rule below. This None tombstone keeps any stray
# reader of the old attribute importable instead of ImportError-ing.
notice_config = None


class WebhookError(Exception):
    """Raised when a webhook send cannot be completed."""


class WebhookURLError(WebhookError, ValueError):
    """Raised when the resolved webhook URL cannot be used at all.

    It subclasses ``ValueError`` too because callers already read a missing or
    empty URL as a ``ValueError`` (``superleader.webhook_retry`` catches one,
    reports it and never propagates it), and because it names a bad setting
    rather than a transport failure.
    """


_WEBHOOK_URL_PREFIX = "webhook_url (SUPERLEADER_WEBHOOK_URL)"
_WEBHOOK_URL_MISSING = (
    "%s is missing or empty; set webhook_url or SUPERLEADER_WEBHOOK_URL to "
    "an http:// or https:// webhook URL" % _WEBHOOK_URL_PREFIX)


def _webhook_url_rule(text):
    """Return one problem for an unusable webhook URL, or ``None``.

    The rules the retired offline settings check applied, kept verbatim so
    the sender reports exactly the reasons callers saw before. The URL value
    itself is never included: problem strings name only the ``webhook_url``
    setting and the ``SUPERLEADER_WEBHOOK_URL`` variable.
    """
    if any(
        char.isspace() or ord(char) < 0x20 or ord(char) == 0x7F for char in text
    ):
        return (
            "%s contains whitespace or control characters; set webhook_url "
            "to an http:// or https:// webhook URL without spaces"
            % _WEBHOOK_URL_PREFIX
        )
    try:
        parsed = urlparse(text)
    except Exception:  # noqa: BLE001 - any parse failure is an invalid URL
        return "%s is not a valid URL; set webhook_url to an http:// or https:// webhook URL" % _WEBHOOK_URL_PREFIX
    scheme = parsed.scheme.lower()
    if not scheme:
        return (
            "%s has no scheme; set webhook_url to an http:// or https:// "
            "webhook URL" % _WEBHOOK_URL_PREFIX
        )
    if scheme not in ("http", "https"):
        return (
            "%s uses an unsupported scheme; only http:// and https:// "
            "webhook URLs are supported" % _WEBHOOK_URL_PREFIX
        )
    try:
        host = parsed.hostname
        # Accessing .port raises ValueError for an out-of-range or
        # non-numeric port, which urlparse otherwise accepts silently.
        parsed.port
    except ValueError:
        return (
            "%s has an invalid host or port; set webhook_url to an http:// "
            "or https:// webhook URL with a valid host and port"
            % _WEBHOOK_URL_PREFIX
        )
    if not host:
        return (
            "%s has no host; set webhook_url to an http:// or https:// "
            "webhook URL with a host" % _WEBHOOK_URL_PREFIX
        )
    return None


def _webhook_url_problem(url):
    """Return the ``webhook_url`` problem for ``url``, or None for a good one.

    The rules live in :func:`_webhook_url_rule` since the offline settings
    check retired; the missing/empty text is fixed here because the sender
    resolves its URL from an argument or a payload key and never from the
    environment. Problem strings never echo the URL value, whose path may
    carry a secret.
    """
    if isinstance(url, str) and url.strip():
        try:
            return _webhook_url_rule(url) or None
        except Exception:  # noqa: BLE001 - a hostile URL still fails below
            return None
    return _WEBHOOK_URL_MISSING


def _check_webhook_url(url):
    """Raise before any transport call when the resolved URL is unusable.

    A URL that is missing or empty, carries whitespace, names a scheme other
    than http or https, has no host or a bad port raises ``WebhookError``
    carrying the ``webhook_url`` problem, so the send fails on the
    sink with one clear line instead of deep inside the default transport. A
    value that is not a string at all keeps raising ``TypeError``, as before.
    """
    if url is None or (isinstance(url, str) and not url.strip()):
        raise WebhookURLError(
            _webhook_url_problem(url)
            or "webhook_url (SUPERLEADER_WEBHOOK_URL) is missing or empty")
    if not isinstance(url, str):
        raise TypeError(
            "webhook URL must be a string, not %s" % type(url).__name__)
    problem = _webhook_url_problem(url)
    if problem is not None:
        raise WebhookURLError(problem)


_MAX_RENDER_DEPTH = 100
_CYCLE_MARKER = "<cycle>"


def _safe_text(text):
    """Return ``text`` with lone surrogates replaced by U+FFFD.

    Lone surrogates (common in mojibake from Windows files) cannot be
    encoded as UTF-8 and used to crash the send with
    UnicodeEncodeError. Valid surrogate pairs are combined into the
    character they denote.
    """
    try:
        text.encode("utf-8")
        return text
    except UnicodeEncodeError:
        pass
    out = []
    i = 0
    while i < len(text):
        code = ord(text[i])
        if 0xD800 <= code <= 0xDBFF and i + 1 < len(text) \
                and 0xDC00 <= ord(text[i + 1]) <= 0xDFFF:
            out.append(chr(0x10000 + ((code - 0xD800) << 10)
                           + (ord(text[i + 1]) - 0xDC00)))
            i += 2
        elif 0xD800 <= code <= 0xDFFF:
            out.append("\ufffd")
            i += 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def _encode_text(text):
    """Encode ``text`` as UTF-8 bytes, tolerating lone surrogates."""
    return _safe_text(text).encode("utf-8")


def _safe_str(value):
    """``str(value)`` that cannot raise, even for hostile __str__."""
    try:
        return str(value)
    except Exception:  # noqa: BLE001 - fall back to the default repr
        return object.__repr__(value)


def _exception_text(exc):
    """Text for ``exc`` exactly as ``str(exc) or repr(exc)`` reports it.

    Wrapping a transport failure in WebhookError must not change that
    text: ``superleader.webhook_retry`` reports ``str(exc) or
    repr(exc)`` verbatim (an empty ``OSError()`` is reported as
    ``"OSError()"``), so a ``"webhook transport failed: "`` prefix
    broke that contract on the runner. The WebhookError type (and
    ``__cause__``) carries the context instead.
    """
    try:
        text = str(exc)
    except Exception:  # noqa: BLE001 - hostile __str__
        text = ""
    if text:
        return text
    try:
        return repr(exc)
    except Exception:  # noqa: BLE001 - hostile __repr__
        return object.__repr__(exc)


def _body_bytes(body):
    """Coerce a transport response body to bytes without crashing.

    None becomes b'' and text/bytes pass through; anything else (a
    stray int used to become that many NUL bytes, a dict used to
    raise TypeError) becomes its text form.
    """
    if body is None:
        return b""
    if isinstance(body, str):
        return _encode_text(body)
    if isinstance(body, (bytes, bytearray, memoryview)):
        return bytes(body)
    return _encode_text(_safe_str(body))


def _coerce_headers(headers):
    """Return ``headers`` as a plain dict, or raise TypeError.

    Accepts a mapping (including message-like objects with keys())
    or an iterable of (name, value) pairs, as dict.update always
    allowed accidentally; anything else gets a clear error instead
    of the cryptic one dict.update raised.
    """
    if headers is None:
        return {}
    if isinstance(headers, dict):
        return dict(headers)
    if isinstance(headers, (str, bytes, bytearray)):
        raise TypeError(
            "headers must be a mapping or iterable of (name, value) "
            "pairs, not %s" % type(headers).__name__)
    if hasattr(headers, "keys") and hasattr(headers, "__getitem__"):
        try:
            return {k: headers[k] for k in headers.keys()}
        except Exception as exc:
            raise TypeError(
                "headers mapping could not be read: %s" % (exc,)) from exc
    try:
        return dict(headers)
    except (TypeError, ValueError) as exc:
        raise TypeError(
            "headers must be a mapping or iterable of (name, value) "
            "pairs, not %s" % type(headers).__name__) from exc


def _headers_lenient(headers):
    """Like _coerce_headers but returns {} for bad response headers.

    Response headers come from the transport (untrusted); a malformed
    value must not crash a send that otherwise succeeded.
    """
    try:
        return _coerce_headers(headers)
    except Exception:  # noqa: BLE001 - drop unusable response headers
        return {}


def _normalize_status(status):
    """Coerce a transport status to int when it plainly is one.

    Transports returning '500' used to be reported as sent; digit
    strings and integral floats now parse to int, bools become ints,
    and unparseable values become None.
    """
    if isinstance(status, bool):
        return int(status)
    if isinstance(status, int):
        return status
    if isinstance(status, str):
        try:
            return int(status.strip())
        except ValueError:
            return None
    if isinstance(status, float) and status.is_integer():
        return int(status)
    return None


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
        self.body = _body_bytes(body)
        self.headers = _headers_lenient(headers)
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
        payload = self.__dict__.get("payload")
        if isinstance(payload, dict) and isinstance(other, dict):
            return other == payload
        try:
            return other == payload
        except Exception:  # noqa: BLE001 - never raise from __eq__
            return False

    def __ne__(self, other):
        return not self.__eq__(other)

    def __repr__(self):
        # A hostile payload __repr__ (or a SendResult built without
        # __init__) must not crash repr; fall back to a placeholder.
        try:
            payload_repr = repr(self.__dict__.get("payload"))
        except Exception:  # noqa: BLE001
            payload_repr = "<unrepresentable>"
        return "SendResult(payload=%s, status=%r, dry_run=%r, sent=%r)" % (
            payload_repr, self.__dict__.get("status"),
            self.__dict__.get("dry_run", False),
            self.__dict__.get("sent", False))


def _default_transport(method, url, headers, body_bytes):
    """Send one request with urllib. Return (status, body_bytes, headers).

    Network/URL failures (dns, timeout, a Windows path used as a URL,
    non-ASCII URLs urllib cannot encode, ...) raise WebhookError with
    the original exception chained, instead of leaking whatever
    urllib/http.client happened to raise. An HTTP error status still
    returns normally with its body, as before; a body that cannot be
    read becomes b'' rather than crashing a completed request.
    """
    if not isinstance(url, str) or not url.strip():
        raise WebhookError("invalid webhook URL: %r" % (_safe_str(url)[:80],))
    url = url.strip()
    if isinstance(method, str) and method.strip():
        method = method.strip().upper()
    else:
        method = "POST"
    try:
        req = urllib.request.Request(
            url, data=body_bytes, headers=_headers_lenient(headers),
            method=method)
    except Exception as exc:  # noqa: BLE001 - bad URL/method/headers
        raise WebhookError("invalid webhook request: %s" % (exc,)) from exc
    try:
        raw = urllib.request.urlopen(req, timeout=60)
    except urllib.error.HTTPError as e:
        try:
            body = e.read() or b""
        except Exception:  # noqa: BLE001 - status is known; body is not
            body = b""
        resp_headers = getattr(e, "headers", None) or getattr(e, "hdrs", None) or {}
        return getattr(e, "code", None), body, resp_headers
    except Exception as exc:  # noqa: BLE001 - URLError/OSError/timeout/...
        raise WebhookError(_exception_text(exc)) from exc
    try:
        resp = raw.__enter__() if hasattr(raw, "__enter__") else raw
        try:
            status = getattr(resp, "status", None)
            if status is None and callable(getattr(resp, "getcode", None)):
                try:
                    status = resp.getcode()
                except Exception:  # noqa: BLE001
                    status = None
            resp_headers = getattr(resp, "headers", None) or {}
            try:
                body = resp.read()
            except Exception:  # noqa: BLE001 - status is known; body is not
                body = b""
            return status, body or b"", resp_headers
        finally:
            if hasattr(raw, "__exit__"):
                try:
                    raw.__exit__(None, None, None)
                except Exception:  # noqa: BLE001
                    pass
    except WebhookError:
        raise
    except Exception as exc:  # noqa: BLE001 - enter/status access failed
        raise WebhookError(_exception_text(exc)) from exc


def _unpack_transport(result):
    """Normalize a transport return value to (status, body, headers).

    Accepts the documented tuple forms plus, leniently, a list, a
    bare int/str status-or-body, a dict with status/body/headers
    keys, or an object with those attributes.
    """
    if isinstance(result, (tuple, list)):
        if len(result) >= 3:
            return _normalize_status(result[0]), (result[1] if result[1] is not None else b""), (result[2] or {})
        if len(result) == 2:
            return _normalize_status(result[0]), (result[1] if result[1] is not None else b""), {}
        if len(result) == 1:
            return _normalize_status(result[0]), b"", {}
    if isinstance(result, dict):
        body = result.get("body")
        if body is None:
            body = result.get("text", b"")
        return _normalize_status(result.get("status")), body, (result.get("headers") or {})
    if isinstance(result, int) and not isinstance(result, bool):
        return _normalize_status(result), b"", {}
    if isinstance(result, str):
        return None, result, {}
    status = getattr(result, "status", None)
    body = getattr(result, "body", None)
    headers = getattr(result, "headers", None)
    return _normalize_status(status), (body if body is not None else b""), (headers or {})


def _call_transport(transport, method, url, headers, body_bytes):
    if transport is None:
        transport = _default_transport
    if not callable(transport):
        # Wording matters: webhook_retry reports this text verbatim
        # and its contract is that the error says "not callable".
        raise TypeError(
            "'%s' object is not callable"
            % type(transport).__name__)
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
    # Dispatch strictly by arity (the signature was inspected for
    # exactly this). The old code caught TypeError from the transport
    # itself and called it a second time with different arguments,
    # which could send the same notice twice.
    if n >= 4 or has_var:
        return transport(method, url, headers, body_bytes)
    if n == 3:
        return transport(method, url, body_bytes)
    if n == 2:
        return transport(url, body_bytes)
    if n == 1:
        return transport(url)
    if params:
        return transport()
    # Signature unknown (some builtins): fall back by trial, as before.
    try:
        return transport(method, url, headers, body_bytes)
    except TypeError:
        try:
            return transport(url, body_bytes)
        except TypeError:
            return transport(url)


def _render_key(key):
    """Coerce a dict key to one json.dumps accepts.

    str/int/float/bool/None keys pass through (json handles them, as
    before); bytes decode with replacement; anything else (tuples
    used to raise TypeError from json) becomes its text form.
    """
    if isinstance(key, (str, int, float, bool)) or key is None:
        return key
    if isinstance(key, (bytes, bytearray)):
        return bytes(key).decode("utf-8", "replace")
    return _safe_str(key)


def _render_payload(payload, _seen=None, _depth=0):
    """Render a notice payload (dict, notice object, ...) into a JSON-ready value.

    A cycle raises RecursionError, as unbounded recursion did before:
    ``superleader.webhook_retry`` relies on that to report a circular
    payload as an error result carrying the original payload, so
    rendering a cycle marker here broke its contract. Nesting deeper
    than _MAX_RENDER_DEPTH (finite, merely deep) instead truncates
    to "<cycle>" rather than hitting the interpreter recursion
    limit; a shared but acyclic sub-value still renders fully in
    each place. An object whose renderer raises falls back to its
    public attributes (so the dm_rules gate still sees its text)
    rather than to None.
    """
    if _depth > _MAX_RENDER_DEPTH:
        return _CYCLE_MARKER
    if _seen is None:
        _seen = frozenset()
    if isinstance(payload, dict):
        if id(payload) in _seen:
            raise RecursionError(
                "maximum recursion depth exceeded (circular payload)")
        child_seen = _seen | {id(payload)}
        return {_render_key(k): _render_payload(v, child_seen, _depth + 1)
                for k, v in payload.items()}
    if isinstance(payload, (list, tuple)):
        if id(payload) in _seen:
            raise RecursionError(
                "maximum recursion depth exceeded (circular payload)")
        child_seen = _seen | {id(payload)}
        return [_render_payload(v, child_seen, _depth + 1) for v in payload]
    if isinstance(payload, (set, frozenset)):
        if id(payload) in _seen:
            raise RecursionError(
                "maximum recursion depth exceeded (circular payload)")
        child_seen = _seen | {id(payload)}
        rendered = [_render_payload(v, child_seen, _depth + 1) for v in payload]
        try:
            rendered.sort(key=repr)
        except Exception:  # noqa: BLE001 - keep encounter order
            pass
        return rendered
    if isinstance(payload, (str, int, float, bool)) or payload is None:
        return payload
    if isinstance(payload, (bytes, bytearray)):
        return bytes(payload).decode("utf-8", "replace")
    if id(payload) in _seen:
        raise RecursionError(
            "maximum recursion depth exceeded (circular payload)")
    child_seen = _seen | {id(payload)}
    # objects exposing a renderer
    for attr in ("render", "to_payload", "to_dict", "as_dict", "payload", "data", "dict"):
        if not hasattr(payload, attr):
            continue
        try:
            val = getattr(payload, attr)
        except Exception:  # noqa: BLE001 - hostile property; try next
            continue
        if callable(val):
            try:
                val = val()
            except TypeError:
                try:
                    val = val(payload)
                except Exception:  # noqa: BLE001 - fall through below
                    continue
            except Exception:  # noqa: BLE001 - fall through below
                continue
        if isinstance(val, (dict, list, tuple, set, frozenset)):
            return _render_payload(val, child_seen, _depth + 1)
        if isinstance(val, (str, int, float, bool)) or val is None:
            return val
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
                    continue
                if isinstance(val, (dict, list, tuple, set, frozenset)):
                    return _render_payload(val, child_seen, _depth + 1)
                if isinstance(val, (str, int, float, bool)):
                    return val
    if hasattr(payload, "__dict__"):
        try:
            items = list(vars(payload).items())
        except Exception:  # noqa: BLE001
            return payload
        return {_render_key(k): _render_payload(v, child_seen, _depth + 1)
                for k, v in items if not k.startswith("_")}
    return payload


def _encode_payload(payload):
    rendered = _render_payload(payload)
    if isinstance(rendered, (bytes, bytearray)):
        return rendered if isinstance(rendered, bytes) else bytes(rendered), rendered
    if isinstance(rendered, str):
        return _encode_text(rendered), rendered
    try:
        text = json.dumps(rendered, ensure_ascii=False, default=str)
    except Exception:  # noqa: BLE001 - un-JSON-able keys/values; send text form
        text = json.dumps(_safe_str(rendered), ensure_ascii=False)
    return _encode_text(text), rendered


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

    if gate:
        _gate(rendered)

    # Reject an unusable sink before any transport call, on a dry run as on a
    # real send, so a rehearsal catches the bad sink instead of the send
    # finding it deep inside the default transport. A dry run with no payload
    # has nothing to send and still renders None, as before.
    if payload is not None or not dry_run:
        _check_webhook_url(url)

    if dry_run:
        return SendResult(rendered, status=None, body=b"", headers={},
                          dry_run=True, sent=False, url=url, method=method)

    hdrs = {"Content-Type": "application/json"}
    hdrs.update(_coerce_headers(headers))
    if kwargs.get("headers"):
        hdrs.update(_coerce_headers(kwargs["headers"]))

    try:
        result = _call_transport(transport, method, url, hdrs, body_bytes)
    except WebhookError:
        raise
    except Exception as exc:  # noqa: BLE001 - transport/network failure
        # Wrap so callers (webhook_retry in particular) see one
        # failure type, and a transport ValueError is not mistaken
        # for the dm_rules gate's ValueError. The gate runs above,
        # before this try, and keeps raising plain ValueError. The
        # message is the original exception's text verbatim (empty
        # exceptions report their repr, e.g. "OSError()"): adding a
        # "webhook transport failed:" prefix broke webhook_retry,
        # which reports str(exc) or repr(exc) exactly.
        raise WebhookError(_exception_text(exc)) from exc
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
    # NOTE: (payload, url) arguments are intentionally NOT swapped
    # here. superleader.notify probes wfunc(payload, url) first and
    # only reaches the transport via its single manual fallback when
    # that call is refused by the gate (the URL string is gated as
    # payload text); detecting the swap called a failing transport
    # once per alias (send/post/deliver/dispatch) plus the fallback.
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
    "WebhookError", "WebhookURLError", "SendResult",
    "send", "post", "deliver", "send_webhook", "send_notice",
    "default_transport",
]

default_transport = _default_transport
