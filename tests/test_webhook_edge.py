"""Edge-case tests for superleader.webhook (SL-H hardening).

Every transport here is fake, and an autouse fixture replaces
``urllib.request.urlopen`` with a guard that raises immediately, so no
test in this file can touch the real network or wait on a socket
timeout (the earlier round timed out after merging main) -- a send
that unexpectedly reaches for the network fails fast instead of
hanging for 60 s per attempt.
"""

import io
import json
import urllib.error
import urllib.request

import pytest

from superleader import webhook

URL = "http://example.com/hook"
PAYLOAD = {"text": "HELP please advise"}


@pytest.fixture(autouse=True)
def _no_real_network(monkeypatch):
    """Fail fast if any code path tries the real urlopen."""

    def boom(*args, **kwargs):
        raise AssertionError("real network attempted in webhook edge tests")

    monkeypatch.setattr(urllib.request, "urlopen", boom)


def _recording_transport(calls, result=(200, b"ok", {})):
    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return result

    return transport


# ---------------------------------------------------------------- empty / missing


def test_missing_url_dry_run_and_none_payload():
    """Empty/missing input: a dry run needs no URL and renders None."""
    result = webhook.send(None, None, dry_run=True)
    assert result.payload is None
    assert result.sent is False
    assert result.dry_run is True


def test_empty_containers_dry_run():
    """Empty dict/list payloads render as themselves in a dry run."""
    assert webhook.send(URL, {}, dry_run=True).payload == {}
    assert webhook.send(URL, [], dry_run=True).payload == []


def test_missing_or_empty_url_with_default_transport_raises_before_network():
    """Bug: a missing/empty/non-string URL reached urllib and crashed
    with a cryptic ValueError (or, worse, a real network attempt).
    It must now be rejected before any transport call."""
    with pytest.raises(ValueError):
        webhook.send(None, PAYLOAD)  # default transport, no fake
    with pytest.raises(ValueError):
        webhook.send("", PAYLOAD)
    with pytest.raises(TypeError):
        webhook.send(123, PAYLOAD)


def test_windows_style_path_url_is_refused_before_the_transport():
    """Bug found: a Windows path used as a URL names neither http nor https,
    and a dry run handed it to the transport as if it were a usable sink.
    notice_config reports the unsupported scheme, so the rehearsal now fails
    on the sink with that one problem, naming the setting and never the path.
    """
    with pytest.raises(webhook.WebhookError) as excinfo:
        webhook.send(r"C:\hooks\local.json", PAYLOAD, dry_run=True)
    assert "webhook_url" in str(excinfo.value)
    assert r"C:\hooks\local.json" not in str(excinfo.value)


# ---------------------------------------------------------------- wrong types


def test_bad_headers_type_raises_typeerror_before_transport():
    """Bug: headers='X: y' or headers=42 crashed inside dict.update
    with a confusing error. Now a clear TypeError, no transport call.
    List-of-pairs headers keep working (existing behaviour)."""
    calls = []
    with pytest.raises(TypeError):
        webhook.send(URL, PAYLOAD, transport=_recording_transport(calls),
                     headers="X: y")
    with pytest.raises(TypeError):
        webhook.send(URL, PAYLOAD, transport=_recording_transport(calls),
                     headers=42)
    assert calls == []

    ok_calls = []
    result = webhook.send(URL, PAYLOAD,
                          transport=_recording_transport(ok_calls),
                          headers=[("X-Extra", "1")])
    assert result.sent is True
    assert ok_calls[0][2]["X-Extra"] == "1"
    assert ok_calls[0][2]["Content-Type"] == "application/json"


def test_non_callable_transport_raises_webhook_error():
    """Bug: transport='nope' died with "'str' object is not callable"
    deep inside the arity-sniffing fallback. Now a WebhookError whose
    text says the transport is "not callable" -- webhook_retry
    reports that text verbatim, so the wording is a contract."""
    with pytest.raises(webhook.WebhookError) as excinfo:
        webhook.send(URL, PAYLOAD, transport="not-a-callable")
    assert "not callable" in str(excinfo.value)
    with pytest.raises(webhook.WebhookError) as excinfo:
        webhook.send(URL, PAYLOAD, transport=123)
    assert "not callable" in str(excinfo.value)


def test_send_result_body_and_headers_wrong_types_do_not_crash():
    """Bug: SendResult(body=123) silently became 123 NUL bytes and
    body={'a': 1} raised TypeError; headers='abc' raised ValueError.
    Bodies now coerce to their text form, bad headers become {}."""
    assert webhook.SendResult({}, body=123).body == b"123"
    assert webhook.SendResult({}, body=1.5).body == b"1.5"
    assert webhook.SendResult({}, body={"a": 1}).body == b"{'a': 1}"
    assert webhook.SendResult({}, headers="abc").headers == {}
    assert webhook.SendResult({}, headers=42).headers == {}

    # Same via a real send whose transport returns odd types.
    def odd_transport(method, url, headers, body_bytes):
        return 200, {"not": "bytes"}, "not-a-dict"

    result = webhook.send(URL, PAYLOAD, transport=odd_transport)
    assert result.sent is True
    assert result.body == b"{'not': 'bytes'}"
    assert result.headers == {}


def test_uninitialised_send_result_repr_and_eq_do_not_crash():
    """Bug: a SendResult made without __init__ (e.g. by unpickling an
    old object) crashed in __repr__/__eq__ on the missing payload."""
    bare = webhook.SendResult.__new__(webhook.SendResult)
    assert bare != {}
    assert "SendResult" in repr(bare)


# ---------------------------------------------------------------- unicode / long


def test_unicode_text_round_trips_through_body():
    """Unicode titles/text (emoji, CJK, accents) survive the JSON body
    byte-for-byte at the json.loads level."""
    payload = {"text": "HELP \u65e5\u672c\u8a9e \U0001f600 caf\u00e9"}
    calls = []
    result = webhook.send(URL, payload, transport=_recording_transport(calls))
    assert result.sent is True
    assert json.loads(calls[0][3].decode("utf-8")) == payload
    assert "\U0001f600".encode("utf-8") in calls[0][3]


def test_lone_surrogate_text_does_not_crash_encoding():
    """Bug: a lone surrogate (from a mojibake Windows file) raised
    UnicodeEncodeError in .encode('utf-8'). It now encodes with
    U+FFFD replacement instead of crashing the send."""
    payload = {"text": "HELP bad \ud800 byte"}
    calls = []
    result = webhook.send(URL, payload,
                          transport=_recording_transport(calls))
    assert result.sent is True
    body_text = json.loads(calls[0][3].decode("utf-8"))["text"]
    assert "HELP bad" in body_text
    assert "\ufffd" in body_text
    # Dry run renders the payload untouched (no crash there either).
    assert webhook.send(URL, payload, dry_run=True).payload == payload


def test_very_long_text_dry_and_send():
    """Boundary: a 100k-character ask is handled quickly, not truncated
    or crashed on."""
    payload = {"text": "HELP " + "word " * 25_000}
    assert webhook.send(URL, payload, dry_run=True).payload == payload
    calls = []
    result = webhook.send(URL, payload, transport=_recording_transport(calls))
    assert result.sent is True
    assert json.loads(calls[0][3]) == payload


def test_windows_path_inside_payload_preserved():
    """Backslashes in a Windows path inside the text survive JSON
    encoding exactly."""
    payload = {"text": r"HELP open C:\Users\missing\hook.json"}
    calls = []
    webhook.send(URL, payload, transport=_recording_transport(calls))
    assert json.loads(calls[0][3]) == payload


def test_invalid_utf8_bytes_value_decodes_with_replacement():
    """Bug: invalid UTF-8 bytes fell back to the repr "b'\\\\xff'",
    leaking repr noise into the payload. Now U+FFFD replacement."""
    payload = {"text": b"HELP \xff".decode("utf-8", "replace")}
    result = webhook.send(URL, {"text": b"HELP \xff"}, dry_run=True)
    assert result.payload == {"text": "HELP \ufffd"}
    assert payload["text"] == "HELP \ufffd"


# ---------------------------------------------------------------- injected failures


def test_transport_oserror_and_timeout_become_webhook_error():
    """Bug: transport OSError/TimeoutError propagated raw, so callers
    had to know every exception a transport might raise. Now wrapped
    in WebhookError with the original chained as __cause__.

    The wrapped message is the original exception's text verbatim
    (no prefix): webhook_retry reports ``str(exc) or repr(exc)``
    exactly, so an empty OSError must surface as ``"OSError()"`` --
    a "webhook transport failed: " prefix broke that on the runner.
    """
    def flaky(exc):
        def transport(method, url, headers, body_bytes):
            raise exc
        return transport

    with pytest.raises(webhook.WebhookError) as excinfo:
        webhook.send(URL, PAYLOAD, transport=flaky(OSError("network down")))
    assert str(excinfo.value) == "network down"
    assert isinstance(excinfo.value.__cause__, OSError)

    with pytest.raises(webhook.WebhookError):
        webhook.send(URL, PAYLOAD, transport=flaky(TimeoutError("too slow")))

    with pytest.raises(webhook.WebhookError) as excinfo:
        webhook.send(URL, PAYLOAD, transport=flaky(OSError()))
    assert str(excinfo.value) == "OSError()"
    assert isinstance(excinfo.value.__cause__, OSError)


def test_three_arg_transport_typeerror_called_once_and_wrapped():
    """Bug: a 3-argument transport raising TypeError internally was
    called TWICE (the arity fallback caught it and retried with
    different arguments), risking a duplicate send. Now exactly one
    call, wrapped as WebhookError."""
    calls = []

    def transport(method, url, body_bytes):
        calls.append((method, url))
        raise TypeError("inner bug")

    with pytest.raises(webhook.WebhookError):
        webhook.send(URL, PAYLOAD, transport=transport)
    assert len(calls) == 1


def test_default_transport_urlerror_becomes_webhook_error(monkeypatch):
    """Injected network failure: urlopen raising URLError surfaces as
    WebhookError (faked urlopen -- no real network)."""
    def failing_urlopen(req, timeout=None):
        raise urllib.error.URLError("dns fail")

    monkeypatch.setattr(urllib.request, "urlopen", failing_urlopen)
    with pytest.raises(webhook.WebhookError) as excinfo:
        webhook.send(URL, PAYLOAD)
    assert "dns fail" in str(excinfo.value)


def test_default_transport_http_error_returns_status(monkeypatch):
    """An HTTP error status is data, not an exception: 503 with its
    body and sent=False (existing behaviour, pinned)."""
    def http_error_urlopen(req, timeout=None):
        raise urllib.error.HTTPError(
            req.full_url, 503, "busy", hdrs={"X-Test": "1"},
            fp=io.BytesIO(b"try later"))

    monkeypatch.setattr(urllib.request, "urlopen", http_error_urlopen)
    result = webhook.send(URL, PAYLOAD)
    assert result.status == 503
    assert result.sent is False
    assert result.body == b"try later"


def test_default_transport_unreadable_body_and_missing_status(monkeypatch):
    """Bug: a response whose read() raised, or which had no .status,
    crashed the send. The status is known/surfaced leniently instead:
    unreadable body -> b'', missing status -> None."""
    class BadRead:
        headers = {}
        status = 200

        def read(self):
            raise OSError("read fail")

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda req, timeout=None: BadRead())
    result = webhook.send(URL, PAYLOAD)
    assert result.status == 200
    assert result.body == b""

    class NoStatus:
        headers = {}

        def read(self):
            return b"hi"

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda req, timeout=None: NoStatus())
    result = webhook.send(URL, PAYLOAD)
    assert result.status is None
    assert result.body == b"hi"


def test_default_transport_windows_path_url_fails_cleanly(monkeypatch):
    """Bug found: a Windows path used as a URL reached urllib, which answered
    "unknown url type" -- one socket attempt for a sink that can never work.
    It names neither http nor https, so it is now refused before any transport
    call and no request is made at all."""
    seen = []

    def urlopen(req, timeout=None):
        seen.append(req.full_url)
        raise urllib.error.URLError("unknown url type")

    monkeypatch.setattr(urllib.request, "urlopen", urlopen)
    with pytest.raises(webhook.WebhookError) as excinfo:
        webhook.send(r"C:\hooks\local.json", PAYLOAD)
    assert "webhook_url" in str(excinfo.value)
    assert seen == []


# ---------------------------------------------------------------- boundaries / cycles


def test_status_boundaries():
    """Boundary statuses: 399 sends, 400/500 do not. A string status
    '500' (bug: previously counted as sent) is parsed to int."""
    for status, expected_sent in ((399, True), (400, False), (500, False)):
        result = webhook.send(
            URL, PAYLOAD,
            transport=lambda m, u, h, b, s=status: (s, b"", {}))
        assert result.status == status
        assert result.sent is expected_sent

    result = webhook.send(URL, PAYLOAD,
                          transport=lambda m, u, h, b: ("500", b"", {}))
    assert result.status == 500
    assert result.sent is False


def test_cyclic_payload_raises_recursion_error():
    """Preserved contract (pinned by webhook_retry): a
    self-referencing payload raises RecursionError before any
    transport call, so webhook_retry can report it as an error
    result carrying the original payload. Rendering a '<cycle>'
    marker instead broke that contract on the runner. A merely
    shared (non-cyclic) sub-dict still renders fully in both places.
    """
    payload = {"text": "HELP loop"}
    payload["self"] = payload
    with pytest.raises(RecursionError):
        webhook.send(URL, payload, dry_run=True)

    calls = []
    with pytest.raises(RecursionError):
        webhook.send(URL, payload, transport=_recording_transport(calls))
    assert calls == []

    shared = {"text": "HELP shared"}
    dag = {"a": shared, "b": shared}
    result = webhook.send(URL, dag, dry_run=True)
    assert result.payload == {"a": shared, "b": shared}


def test_deeply_nested_payload_does_not_crash():
    """Bug: finite nesting deeper than the recursion limit raised
    RecursionError. Rendering now caps depth with a marker (unlike
    a true cycle, which raises -- see the test above)."""
    deep = {"text": "HELP deep"}
    cur = deep
    for _ in range(600):
        cur["n"] = {}
        cur = cur["n"]
    result = webhook.send(URL, deep, dry_run=True)
    assert result.payload["text"] == "HELP deep"
    assert "<cycle>" in json.dumps(result.payload)


def test_non_string_dict_keys_coerced_for_json():
    """Bug: tuple/bytes dict keys raised TypeError from json.dumps
    ('keys must be str, int, ...'), even on a dry run. They are now
    coerced to strings; int keys keep working as before."""
    calls = []
    payload = {(1, 2): "x", b"name": "HELP keys", 3: "y"}
    result = webhook.send(URL, payload, transport=_recording_transport(calls))
    assert result.sent is True
    body = json.loads(calls[0][3].decode("utf-8"))
    assert body["(1, 2)"] == "x"
    assert body["name"] == "HELP keys"
    assert body["3"] == "y"


def test_set_payload_renders_as_sorted_list():
    """Bug: a set payload was sent as its nondeterministic repr string.
    Sets now render as a list sorted by repr (deterministic body)."""
    calls = []
    result = webhook.send(URL, {"text": "HELP tags", "tags": {"b", "a", "c"}},
                          transport=_recording_transport(calls))
    assert result.sent is True
    body = json.loads(calls[0][3])
    assert body["tags"] == ["a", "b", "c"]


def test_object_whose_render_raises_falls_back_to_attrs():
    """Bug: an object whose render() raised ValueError rendered as
    None -- losing the payload AND bypassing the dm_rules gate
    (rendered text was None, so the gate let anything through).
    Rendering now falls back to the object's public attributes, and
    the gate still blocks a disallowed text carried that way."""
    class BadRender:
        def __init__(self, text):
            self.text = text

        def render(self):
            raise ValueError("boom")

    result = webhook.send(URL, BadRender("HELP from attrs"), dry_run=True)
    assert result.payload == {"text": "HELP from attrs"}

    calls = []
    with pytest.raises(ValueError):
        webhook.send(URL, BadRender("DONE finished"),
                     transport=_recording_transport(calls))
    assert calls == []


def test_swapped_payload_and_url_arguments_follow_url_payload_order():
    """Preserved contract: send() keeps (url, payload) order.
    send(payload_dict, url_string) treats the URL string as the
    payload and the dm_rules gate refuses it before any transport
    call. superleader.notify relies on exactly that: it probes
    wfunc(payload, url) first, and only its single manual fallback
    reaches a failing transport -- detecting the swap called the
    failing transport once per alias (5 calls, runner failure)."""
    calls = []
    with pytest.raises(ValueError):
        webhook.send(PAYLOAD, URL, transport=_recording_transport(calls))
    assert calls == []


def test_none_payload_sends_json_null_via_fake_transport():
    """Missing payload (existing behaviour, pinned): a None payload
    encodes to b'null' through a fake transport."""
    calls = []
    result = webhook.send(URL, None, transport=_recording_transport(calls))
    assert result.sent is True
    assert calls[0][3] == b"null"
    assert result.payload is None
