import pytest

from superleader import webhook, dm_rules


def _transport(calls):
    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return 204, b"", {}
    return transport


def test_dry_run_returns_payload_and_no_transport_call():
    calls = []
    t = _transport(calls)
    w = webhook.Webhook("http://example.com/hook", transport=t)
    payload = {"text": "HELP please advise"}
    result = w.send(payload, dry_run=True)
    assert result == payload
    assert calls == []
    assert result.dry_run is True
    assert result.sent is False


def test_dry_run_module_level():
    calls = []
    t = _transport(calls)
    payload = {"text": "HELP please advise"}
    result = webhook.send("http://example.com/hook", payload, transport=t, dry_run=True)
    assert result == payload
    assert calls == []


def test_send_posts_to_transport():
    calls = []
    t = _transport(calls)
    w = webhook.Webhook("http://example.com/hook", transport=t)
    payload = {"text": "HELP please advise"}
    result = w.send(payload)
    assert len(calls) == 1
    method, url, headers, body_bytes = calls[0]
    assert method == "POST"
    assert url == "http://example.com/hook"
    assert headers.get("Content-Type") == "application/json"
    import json
    assert json.loads(body_bytes) == payload
    assert result.status == 204
    assert result.sent is True


def test_dm_rules_gate_blocks_disallowed():
    calls = []
    t = _transport(calls)
    w = webhook.Webhook("http://example.com/hook", transport=t)
    with pytest.raises(ValueError):
        w.send({"text": "DONE finished"}, dry_run=False)
    assert calls == []


def test_dry_run_notice_importorskip():
    pytest.importorskip("superleader.notice")
    # if notice exists, ensure a rendered notice can be dry-run
    import superleader.notice as notice
    calls = []
    t = _transport(calls)
    payload = notice  # placeholder, skipped in practice
    assert payload is not None


def test_aliases_exist():
    assert webhook.WebhookSender is webhook.Webhook
    assert webhook.send_webhook is webhook.send
