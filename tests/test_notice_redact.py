import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import notice_redact


def test_labelled_bearer_and_sk_secrets_removed_from_help_sentence():
    token = "tok-sentinel-111"
    password = "pw-sentinel-222"
    api_key = "key-sentinel-333"
    bearer = "bearer-sentinel-444"
    sk_token = "sk-sentinel555"
    text = (
        f"HELP check token={token} password: {password} "
        f"api_key = {api_key} Bearer {bearer} and {sk_token} please"
    )

    out = notice_redact.redact_text(text)

    for sentinel in (token, password, api_key, bearer, sk_token):
        assert sentinel not in out
    # Key names and the rest of the sentence survive.
    assert "HELP" in out
    assert "token=" in out
    assert "password:" in out
    assert "api_key" in out
    assert "Bearer" in out
    assert "please" in out
    assert "[redacted]" in out


def test_hooks_url_replaced_whole_and_loopback_url_unchanged():
    sentinel = "hook-sentinel-999"
    url = f"http://127.0.0.1:8765/api/hooks/{sentinel}"
    out = notice_redact.redact_text(f"HELP see {url} now")

    assert sentinel not in out
    assert url not in out
    assert "http://127.0.0.1:8765/api/hooks" not in out
    assert "[redacted]" in out
    assert "now" in out

    loopback = "http://127.0.0.1:8765/notice"
    assert notice_redact.redact_text(loopback) == loopback
    assert notice_redact.redact_text(f"HELP {loopback} ok") == f"HELP {loopback} ok"


def test_32_character_hex_run_replaced():
    hex_run = "0123456789abcdef" * 2
    assert len(hex_run) == 32
    out = notice_redact.redact_text(f"HELP ref {hex_run} end")
    assert hex_run not in out
    assert "[redacted]" in out
    assert "end" in out


def test_redact_payload_top_level_strings_only_without_mutating_input():
    sentinel = "payload-sentinel-777"
    payload = {
        "text": f"token={sentinel} please",
        "count": 3,
        "ok": True,
        "items": [f"token={sentinel}"],
        "nested": {"token": sentinel},
        "nothing": None,
    }
    original_text = payload["text"]

    out = notice_redact.redact_payload(payload)

    assert out is not payload
    assert sentinel not in out["text"]
    assert "[redacted]" in out["text"]
    assert "please" in out["text"]
    # Non-string values are left unchanged.
    assert out["count"] == 3
    assert out["ok"] is True
    assert out["items"] == [f"token={sentinel}"]
    assert out["nested"] == {"token": sentinel}
    assert out["nothing"] is None
    # Input dict was not mutated.
    assert payload["text"] == original_text
    assert sentinel in payload["text"]


def test_none_non_string_and_idempotence():
    assert notice_redact.redact_text(None) == ""
    assert notice_redact.redact_text(12345) == "12345"

    class _Bag:
        def __str__(self):
            return "HELP token=bag-sentinel-1 end"

    out = notice_redact.redact_text(_Bag())
    assert "bag-sentinel-1" not in out
    assert "token=" in out
    assert "end" in out

    text = (
        "HELP token=tok-sentinel-111 password: pw-sentinel-222 "
        "api_key = key-sentinel-333 Bearer bearer-sentinel-444 "
        "sk-sentinel555 http://127.0.0.1:8765/api/hooks/hook-sentinel-999 "
        + "0123456789abcdef" * 2
    )
    once = notice_redact.redact_text(text)
    twice = notice_redact.redact_text(once)
    assert twice == once


def test_authorization_basic_secret_and_apikey_labels():
    text = (
        "HELP Authorization: Bearer auth-sentinel-1 "
        "Basic basic-sentinel-2 secret=sec-sentinel-3 apikey: api-sentinel-4"
    )
    out = notice_redact.redact_text(text)
    for sentinel in (
        "auth-sentinel-1",
        "basic-sentinel-2",
        "sec-sentinel-3",
        "api-sentinel-4",
    ):
        assert sentinel not in out
    assert "Authorization:" in out
    assert "secret=" in out
    assert "apikey:" in out


def test_plain_text_unchanged():
    text = "HELP please check the notice at noon"
    assert notice_redact.redact_text(text) == text


def test_arrow_separator_quoted_bearer_and_sk_underscore_variant():
    text = (
        "HELP token => arrow-sentinel-1 Bearer \"bearer-sentinel-2\" "
        "sk_live-sentinel3 end"
    )
    out = notice_redact.redact_text(text)
    for sentinel in ("arrow-sentinel-1", "bearer-sentinel-2", "sk_live-sentinel3"):
        assert sentinel not in out
    assert "token =>" in out
    assert "end" in out
    assert notice_redact.redact_text(out) == out


def test_long_base64_run_replaced():
    run = "aB1+" * 8  # 32 base64 characters, including '+' 
    assert len(run) == 32
    out = notice_redact.redact_text(f"HELP {run} end")
    assert run not in out
    assert "[redacted]" in out
    padded = "aB1+" * 7 + "aB1="
    assert len(padded) == 32
    assert padded not in notice_redact.redact_text(f"HELP {padded} end")
