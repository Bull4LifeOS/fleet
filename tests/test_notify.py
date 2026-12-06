import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest

from superleader import notify, dm_rules


def test_import():
    import superleader.notify  # noqa


def test_disallowed_not_sent():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, body_bytes))
        return 200, b""

    result = notify.notify("DONE the work", webhook_url="http://example.com/x",
                           transport=transport)
    assert result is None
    assert calls == []


def test_disallowed_not_written(tmp_path):
    p = tmp_path / "out.txt"
    result = notify.notify("DONE the work", path=p)
    assert result is None
    assert not p.exists()


def test_dry_run_no_side_effects(tmp_path):
    calls = []
    p = tmp_path / "out.txt"

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, body_bytes))
        return 200, b""

    result = notify.notify("HELP please", webhook_url="http://example.com/x",
                           path=p, transport=transport, dry_run=True)
    assert calls == []
    assert not p.exists()
    assert result is not None
    # payload carries both keys
    assert "text" in result and "content" in result


def test_allowed_sends_webhook():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, body_bytes))
        return 200, b""

    result = notify.notify("HELP please", webhook_url="http://example.com/x",
                           transport=transport)
    assert len(calls) == 1
    assert calls[0][1] == "http://example.com/x"


def test_allowed_writes_file(tmp_path):
    p = tmp_path / "sub" / "out.txt"
    result = notify.notify("HELP please", path=p)
    assert p.exists()
    content = p.read_text(encoding="utf-8")
    assert "HELP please" in content


def test_plain_payload_degraded():
    # When notice module absent, still accepts plain payload.
    calls = []
    def transport(method, url, headers, body_bytes):
        calls.append(body_bytes)
        return 200, b""
    payload = {"text": "HELP please", "content": "HELP please"}
    result = notify.notify(payload, webhook_url="http://example.com/x", transport=transport)
    assert len(calls) == 1


def test_notifier_class():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(url)
        return 200, b""

    n = notify.Notifier(webhook_url="http://example.com/x", transport=transport)
    n.notify("HELP please")
    assert len(calls) == 1
