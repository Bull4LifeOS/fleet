"""Wire test: notice._build redacts secrets after the gate and before the payload.

The fakes below are short in-memory values, never real credentials. No
test writes outside ``tmp_path``, prints a value, or uses the network.
"""

from superleader import notice, notice_redact


def test_allowed_labelled_scheme_and_key_secrets_are_redacted_in_both_fields():
    labelled = "fake-label-1"
    scheme = "fake-scheme-2"
    key = "sk-fake-key-3"
    text = f"HELP rotate token={labelled} then Bearer {scheme} and {key} now"

    payload = notice.build(text)

    assert payload is not None
    assert payload["text"] == payload["content"]
    out = payload["text"]
    for value in (labelled, scheme, key):
        assert value not in out
    assert out.count("[redacted]") == 3
    assert "token=" in out
    assert "Bearer" in out
    assert "now" in out


def test_plain_notice_is_unchanged_and_the_same_build_repeats():
    text = "HELP please check the build at noon"
    expected = {"text": text, "content": text}

    assert notice.build(text) == expected
    assert notice.build(text) == expected


def test_redaction_is_idempotent_on_a_secret_notice():
    text = "HELP rotate password=fake-idem-4 now"

    once = notice.build(text)
    assert once is not None
    assert "fake-idem-4" not in once["text"]
    assert notice.build(once["text"]) == once
    assert notice.build(text) == once


def test_gate_refuses_before_any_redaction_runs(monkeypatch):
    def _must_not_run(value):
        raise AssertionError("redaction ran before the gate refused")

    monkeypatch.setattr(notice_redact, "redact_text", _must_not_run)

    assert notice.build("DONE rotate token=fake-gate-5") is None
