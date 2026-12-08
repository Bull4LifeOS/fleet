"""Edge-case hardening tests for superleader.notice_redact.

The module only imports ``re`` and deliberately performs no I/O,
subprocess, or network work; the injected-failure test fakes those
entry points so any accidental call would raise. Tests whose docstring
starts with "Bug found:" pin a crash or leak that the pre-hardening
module actually exhibited.
"""

import builtins
import socket
import subprocess

from superleader import notice_redact


def _raiser(*args, **kwargs):
    raise OSError("injected external failure")


class _RaisingStr:
    """Object whose __str__ always raises."""

    def __str__(self):
        raise RuntimeError("boom from __str__")


class _NonStrStr:
    """Object whose __str__ illegally returns a non-string."""

    def __str__(self):
        return 123  # type: ignore[return-value]


class _UnreadableItemsDict(dict):
    """Mapping whose items() cannot be read by the redactor."""

    def items(self):
        raise RuntimeError("boom from items")


def test_empty_and_missing_input_return_empty_values():
    """Bug found: calling either public function with no argument raised TypeError."""
    assert notice_redact.redact_text() == ""
    assert notice_redact.redact_text(None) == ""
    assert notice_redact.redact_text("") == ""
    assert notice_redact.redact_payload() == {}
    assert notice_redact.redact_payload(None) == {}
    assert notice_redact.redact_payload({}) == {}


def test_wrong_scalar_types_are_coerced_without_raising():
    """Scalars and containers are stringified, and any secret inside is scrubbed."""
    assert notice_redact.redact_text(123) == "123"
    assert notice_redact.redact_text(1.5) == "1.5"
    assert notice_redact.redact_text(True) == "True"
    joined = notice_redact.redact_text(["token=scalar-sentinel end"])
    assert "scalar-sentinel" not in joined
    assert "token=[redacted]" in joined
    # Bytes are still scrubbed even though their repr carries a prefix.
    assert "bytes-sentinel" not in notice_redact.redact_text(b"token=bytes-sentinel")


def test_unstringifiable_objects_fail_closed():
    """Bug found: an object whose __str__ raised or returned a non-string crashed redact_text."""
    assert notice_redact.redact_text(_RaisingStr()) == ""
    assert notice_redact.redact_text(_NonStrStr()) == ""


def test_payload_accepts_iterables_and_survives_unreadable_mappings():
    """Bug found: redact_payload raised when a mapping's items() failed."""
    pairs = [("note", "token=pair-sentinel")]
    assert notice_redact.redact_payload(pairs) == {"note": "token=[redacted]"}
    assert notice_redact.redact_payload("not a mapping") == {}
    assert notice_redact.redact_payload(42) == {}
    evil = _UnreadableItemsDict(note="token=evil-sentinel")
    assert notice_redact.redact_payload(evil) == {}


def test_unicode_titles_and_values_are_preserved_or_redacted():
    """Unicode text passes through unchanged, while unicode secrets are still scrubbed."""
    title = "HELP café déploiement échoué 🚨 تعطل"
    assert notice_redact.redact_text(title) == title
    out = notice_redact.redact_text("token=café-🚨-sentinel end")
    assert "café-🚨-sentinel" not in out
    assert out == "token=[redacted] end"


def test_very_long_strings_do_not_crash_or_leak():
    """Large plain, unicode, and labelled inputs stay linear and leak nothing."""
    long_plain = "HELP " + "fix the thing " * 5000
    assert notice_redact.redact_text(long_plain) == long_plain
    long_unicode = "HELP " + "é🚨" * 10000
    assert notice_redact.redact_text(long_unicode) == long_unicode
    secret = "tok-" + "a" * 100000
    assert notice_redact.redact_text("token=" + secret + " end") == "token=[redacted] end"
    many = " ".join("token=v%d" % index for index in range(2000))
    out = notice_redact.redact_text(many)
    assert "token=v0" not in out
    assert out.count("[redacted]") == 2000


def test_windows_style_paths_are_kept_unless_they_carry_a_labelled_secret():
    """Windows-style paths survive, but a secret embedded in one is redacted."""
    text = r"HELP inspect C:\board\row.txt and \\server\share\file.txt now"
    assert notice_redact.redact_text(text) == text
    secret = "path-sentinel"
    out = notice_redact.redact_text(r"C:\board\token=" + secret + r"\row.txt")
    assert secret not in out
    assert out == r"C:\board\token=[redacted]"


def test_injected_io_subprocess_and_network_failures_are_never_hit(monkeypatch):
    """Fake every external entry point so any real I/O, subprocess, or network call would raise."""
    monkeypatch.setattr(builtins, "open", _raiser)
    monkeypatch.setattr(socket, "socket", _raiser)
    monkeypatch.setattr(socket, "create_connection", _raiser)
    monkeypatch.setattr(subprocess, "run", _raiser)
    monkeypatch.setattr(subprocess, "Popen", _raiser)

    text = "token=io-sentinel and http://127.0.0.1:8765/api/hooks/hook-sentinel"
    out = notice_redact.redact_text(text)
    assert "io-sentinel" not in out
    assert "hook-sentinel" not in out
    payload = notice_redact.redact_payload({"text": "password=payload-sentinel"})
    assert payload == {"text": "password=[redacted]"}


def test_boundary_values_for_labels_schemes_and_runs():
    """Labels and schemes with no value stay put, and the 31/32 character run boundary holds."""
    for text in ("token=", "token= ", "token=,", "Bearer ", "Bearer ,", "sk-", "sk-."):
        assert notice_redact.redact_text(text) == text
    run31 = "a" * 31
    run32 = "a" * 32
    assert notice_redact.redact_text(run31) == run31
    assert notice_redact.redact_text(run32) == "[redacted]"
    # Padded base64 boundary: 30 data characters plus == and 31 plus =.
    assert notice_redact.redact_text("b" * 30 + "==") == "[redacted]"
    assert notice_redact.redact_text("c" * 31 + "=") == "[redacted]"


def test_double_equals_separator_does_not_leak_its_value():
    """Bug found: a token==value assignment leaked the value after the double equals."""
    out = notice_redact.redact_text("if token==double-eq-sentinel then stop")
    assert "double-eq-sentinel" not in out
    assert out == "if token==[redacted] then stop"
    assert notice_redact.redact_text(out) == out


def test_idempotence_with_punctuation_quotes_and_existing_redactions():
    """A second pass over punctuation, quotes, schemes, and existing placeholders changes nothing."""
    text = (
        "token='quoted-sentinel-1', password=[redacted]. "
        "Bearer [redacted], sk-live-sentinel2. "
        "http://127.0.0.1:8765/api/hooks/hook-sentinel3)"
    )
    once = notice_redact.redact_text(text)
    assert once == notice_redact.redact_text(once)
    for sentinel in ("quoted-sentinel-1", "sk-live-sentinel2", "hook-sentinel3"):
        assert sentinel not in once
    assert "token=" in once
    assert "password=" in once
    assert "[redacted]" in once


def test_payload_redacts_top_level_strings_and_preserves_other_values():
    """Only top-level string values change; other values and the input dict are untouched."""
    payload = {
        "text": "token=payload-sentinel",
        "é": "password=unicode-sentinel",
        "count": 0,
        "ok": False,
        "nothing": None,
        "items": ["token=payload-sentinel"],
    }
    snapshot = dict(payload)
    snapshot["items"] = list(payload["items"])

    out = notice_redact.redact_payload(payload)

    assert out is not payload
    assert out["text"] == "token=[redacted]"
    assert out["é"] == "password=[redacted]"
    assert out["count"] == 0
    assert out["ok"] is False
    assert out["nothing"] is None
    assert out["items"] == ["token=payload-sentinel"]
    assert payload == snapshot
