"""Tests for webhook URL validation before any transport call (SL-G).

An unusable sink must fail as one ``WebhookError`` that names the notice
setting, before the injected transport is called, on a dry run as well as on
a real send -- so a rehearsal catches the bad sink instead of the real send.
The wording is :mod:`superleader.notice_config`'s ``webhook_url`` problem, so
the sender reports what the offline settings check reports and never echoes
the URL value (its path may carry a secret).

Every transport here is a recording fake and no URL is fetched, so nothing in
this file touches the network.
"""

import json

import pytest

from superleader import notice_config, webhook

VALID_HTTP = "http://127.0.0.1:8765/hook"
VALID_HTTPS = "https://example.com/hook"
PAYLOAD = {"text": "HELP please advise"}
DISALLOWED = {"text": "DONE finished"}
SECRET = "sentinel-userinfo-and-query-must-not-leak"

# Every shape notice_config reports as an unusable webhook URL.
BAD_URLS = [
    None,
    "",
    "   ",
    "hooks.example.com/hook",
    "ftp://example.com/hook",
    "http:///hook",
    "https://",
    "http://example.com:99999/hook",
    "http://example.com:abc/hook",
    "http://example.com/a b",
    " http://example.com/hook",
    "http://example.com/hook ",
]


def _recording_transport(calls):
    """Return a transport that records one call and answers success."""

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return 200, b"ok", {}

    return transport


def _webhook_problems(url):
    """notice_config's webhook_url problems for ``url`` (no environ read)."""
    return [
        problem
        for problem in notice_config.problems(environ={}, webhook_url=url)
        if "webhook_url" in problem
    ]


def _send(calls, url, payload=PAYLOAD, **kwargs):
    """One module-level send through a recording transport."""
    kwargs.setdefault("transport", _recording_transport(calls))
    return webhook.send(url, payload, **kwargs)


# ------------------------------------------------------------ bad URLs raise


@pytest.mark.parametrize("bad_url", BAD_URLS)
def test_module_send_raises_webhook_error_for_a_bad_url(bad_url):
    """A bad sink is one WebhookError naming webhook_url, not a transport
    failure deep inside the default transport."""
    calls = []
    with pytest.raises(webhook.WebhookError) as excinfo:
        _send(calls, bad_url)
    text = str(excinfo.value)
    assert "webhook_url" in text
    assert "\n" not in text
    assert calls == []


@pytest.mark.parametrize("bad_url", BAD_URLS)
def test_webhook_object_send_raises_webhook_error_for_a_bad_url(bad_url):
    """The bound sender validates the same way as the module helper."""
    calls = []
    sender = webhook.Webhook(bad_url, transport=_recording_transport(calls))
    with pytest.raises(webhook.WebhookError) as excinfo:
        sender.send(PAYLOAD)
    assert "webhook_url" in str(excinfo.value)
    assert calls == []


def test_non_string_url_raises_type_error_before_transport():
    """A value that is not even a string keeps its TypeError, still before
    any transport call."""
    calls = []
    with pytest.raises(TypeError):
        _send(calls, 123)
    assert calls == []


def test_bad_url_error_is_a_webhook_error_and_a_value_error():
    """The raised error is a ``WebhookError`` whose text names the setting,
    and also a ``ValueError``: callers already read a missing or empty URL as
    one (``superleader.webhook_retry`` reports it instead of propagating it).
    """
    calls = []
    with pytest.raises(webhook.WebhookError) as excinfo:
        _send(calls, None)
    assert isinstance(excinfo.value, ValueError)
    assert isinstance(excinfo.value, webhook.WebhookURLError)
    assert calls == []


# ------------------------------------------------- transport is never called


@pytest.mark.parametrize("dry_run", [False, True])
@pytest.mark.parametrize("bad_url", BAD_URLS)
def test_transport_is_never_called_for_a_bad_url(bad_url, dry_run):
    """The validation runs before the send starts, so a rehearsal fails on
    the sink exactly as a real send does -- and the transport sees neither."""
    calls = []
    with pytest.raises(webhook.WebhookError):
        _send(calls, bad_url, dry_run=dry_run)
    assert calls == []


@pytest.mark.parametrize("dry_run", [False, True])
def test_object_transport_is_never_called_for_a_bad_url(dry_run):
    """The bound sender, dry run or real send, never reaches the transport."""
    calls = []
    sender = webhook.Webhook("ftp://example.com/hook",
                             transport=_recording_transport(calls),
                             dry_run=dry_run)
    with pytest.raises(webhook.WebhookError):
        sender.send(PAYLOAD)
    assert calls == []


def test_dry_run_with_no_payload_and_no_url_still_renders_none():
    """Nothing to send means no sink to check: a dry run with no payload
    still renders None without touching the transport, as before."""
    calls = []
    result = _send(calls, None, payload=None, dry_run=True)
    assert result.payload is None
    assert result.sent is False
    assert calls == []


def test_real_send_with_no_payload_and_no_url_raises_before_transport():
    """A real send encodes a null payload, so it still needs a usable sink:
    the missing URL fails before the transport is called."""
    calls = []
    with pytest.raises(webhook.WebhookError):
        _send(calls, None, payload=None)
    assert calls == []


# ------------------------------------------------------- URL resolution


def test_payload_url_key_is_validated_when_no_url_argument():
    """Bug found: a payload ``url`` key was used as the sink without ever
    being checked, so a bad one reached the transport like a good one."""
    calls = []
    with pytest.raises(webhook.WebhookError):
        _send(calls, None,
              payload={"text": "HELP please advise", "url": "ftp://example.com/hook"})
    assert calls == []


def test_payload_url_key_is_used_when_no_url_argument():
    """A usable payload ``url`` key still resolves and sends, as today."""
    calls = []
    result = _send(calls, None,
                   payload={"text": "HELP please advise", "url": VALID_HTTP})
    assert result.sent is True
    assert [call[1] for call in calls] == [VALID_HTTP]


# --------------------------------------------------------- problem wording


@pytest.mark.parametrize(
    "bad_url",
    [
        "ftp://example.com/hook",
        "http:///hook",
        "https://",
        "http://example.com:99999/hook",
        "http://example.com:abc/hook",
    ],
)
def test_error_text_is_the_notice_config_problem_text(bad_url):
    """The error text is notice_config's own webhook_url problem, so the
    sender and the offline settings check name the same reason."""
    calls = []
    with pytest.raises(webhook.WebhookError) as excinfo:
        _send(calls, bad_url, dry_run=True)
    assert str(excinfo.value) == _webhook_problems(bad_url)[0]
    assert calls == []


def test_missing_url_error_text_is_the_notice_config_problem_text():
    """A URL that was never set reads as notice_config's missing setting."""
    calls = []
    with pytest.raises(webhook.WebhookError) as excinfo:
        _send(calls, None, dry_run=True)
    assert str(excinfo.value) == _webhook_problems(None)[0]


@pytest.mark.parametrize(
    "bad_url",
    [
        "http://example.com/a b",
        "http://example.com/a\tb",
        " http://example.com/hook",
        "http://example.com/hook ",
    ],
)
def test_whitespace_url_error_text_names_whitespace(bad_url):
    """A URL with whitespace anywhere in it -- including padding, which
    notice_config strips before it parses -- reports that reason."""
    calls = []
    with pytest.raises(webhook.WebhookError) as excinfo:
        _send(calls, bad_url, dry_run=True)
    assert "whitespace" in str(excinfo.value)
    assert calls == []


@pytest.mark.parametrize(
    "bad_url",
    [
        "ftp://user:%s@" "example.com/hook?token=%s" % (SECRET, SECRET),
        "http://user:%s@" "example.com:99999/hook?token=%s" % (SECRET, SECRET),
        "http://example.com:abc/%s?q=%s" % (SECRET, SECRET),
        "http:///%s" % SECRET,
    ],
)
def test_error_text_never_leaks_userinfo_or_query(bad_url):
    """A webhook URL can carry credentials or a token in its userinfo or
    query; the problem names the setting and the reason, never the value."""
    calls = []
    with pytest.raises(webhook.WebhookError) as excinfo:
        _send(calls, bad_url, dry_run=True)
    text = str(excinfo.value)
    assert SECRET not in text
    assert "user:" not in text
    assert "token=" not in text
    assert "?q=" not in text


# --------------------------------------------------------- valid URLs send


@pytest.mark.parametrize("url", [VALID_HTTP, VALID_HTTPS])
def test_valid_url_sends_through_the_injected_transport(url):
    """http and https URLs still send exactly as before: one transport call,
    the same URL, the JSON body and the Content-Type header."""
    calls = []
    result = _send(calls, url)
    assert result.sent is True
    assert result.status == 200
    assert len(calls) == 1
    method, sent_url, headers, body = calls[0]
    assert method == "POST"
    assert sent_url == url
    assert headers.get("Content-Type") == "application/json"
    assert json.loads(body) == PAYLOAD


@pytest.mark.parametrize("url", [VALID_HTTP, VALID_HTTPS])
def test_valid_url_object_sends_through_the_injected_transport(url):
    """The bound sender sends a valid URL exactly as the module helper."""
    calls = []
    result = webhook.Webhook(url, transport=_recording_transport(calls)).send(PAYLOAD)
    assert result.sent is True
    assert [call[1] for call in calls] == [url]


@pytest.mark.parametrize("url", [VALID_HTTP, VALID_HTTPS])
def test_valid_url_dry_run_returns_the_payload_without_transport(url):
    """A valid URL validates too, so a dry run of a good sink still returns
    the rendered payload and calls no transport."""
    calls = []
    result = _send(calls, url, dry_run=True)
    assert result == PAYLOAD
    assert result.dry_run is True
    assert calls == []


# --------------------------------------------------------------- gate order


@pytest.mark.parametrize("dry_run", [False, True])
def test_dm_rules_gate_runs_before_url_validation(dry_run):
    """Bug found: a payload dm_rules refuses must still raise its ValueError
    before any transport call, even when the URL is also unusable."""
    calls = []
    with pytest.raises(ValueError, match="dm_rules"):
        _send(calls, "ftp://example.com/hook", payload=DISALLOWED, dry_run=dry_run)
    assert calls == []


def test_dm_rules_gate_runs_before_url_validation_for_the_object():
    """The bound sender keeps the gate ahead of the URL check too."""
    calls = []
    sender = webhook.Webhook("ftp://example.com/hook",
                             transport=_recording_transport(calls))
    with pytest.raises(ValueError, match="dm_rules"):
        sender.send(DISALLOWED)
    assert calls == []
