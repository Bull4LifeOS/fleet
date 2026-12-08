"""Hardening tests for superleader.notify degenerate inputs.

Messy real input must never crash a lead agent running the kit: empty
and missing text, wrong types, unicode and very long strings,
Windows-style paths, non-JSON payloads, and injected I/O, transport and
module failures. Tests whose docstring says "Bug found" pin behaviour
that was broken before the fix in superleader/notify.py; the rest pin
behaviour that already held, so a refactor cannot silently change it.
"""

import json
from types import SimpleNamespace

import pytest

from superleader import notify


class _BadStr:
    """An object whose str() and repr() both raise."""

    def __str__(self):
        raise RuntimeError("bad str")

    __repr__ = __str__


def _spy_transport(calls):
    def transport(method, url, headers, body):
        calls.append((method, url, headers, body))
        return 200, b""

    return transport


def test_empty_and_missing_input_returns_none():
    assert notify.notify() is None
    assert notify.notify(None) is None
    assert notify.notify("") is None
    assert notify.notify("   \n\t") is None
    assert notify.notify(text="") is None
    assert notify.notify(payload=None) is None


def test_empty_payload_dict_is_not_returned_ungated():
    """Bug found: notify({}) returned {} and notify({"foo": "bar"})
    returned the dict untouched, bypassing the dm_rules gate entirely.
    A payload with no allowed ask text is now refused like any other
    disallowed DM, and a payload carrying its own text is gated on it.
    """
    assert notify.notify({}) is None
    assert notify.notify({"foo": "bar"}) is None
    assert notify.notify(payload={}) is None
    assert notify.notify({"text": None}) is None
    assert notify.notify(payload={"text": "DONE the work"}, dry_run=True) is None
    result = notify.notify(payload={"text": "HELP please"}, dry_run=True)
    assert result is not None
    assert result["text"] == "HELP please"


def test_wrong_typed_text_is_refused_and_creates_nothing(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    for value in (123, 4.5, ["HELP please"], {"text": 123}, {"text": object()}):
        assert notify.notify(value, dry_run=True) is None
    assert list(tmp_path.iterdir()) == []


def test_text_whose_str_raises_does_not_crash():
    """Bug found: _text_of called str(value) unguarded, so an object
    whose __str__ raises (as kwargs text or dict text) propagated.
    """
    assert notify.notify(text=_BadStr(), dry_run=True) is None
    assert notify.notify({"text": _BadStr()}, dry_run=True) is None
    assert notify.notify(_BadStr(), dry_run=True) is None


def test_self_referential_dict_does_not_recurse():
    """Bug found: a dict whose "text" is itself sent _text_of into
    unbounded recursion (RecursionError). The depth guard now refuses it.
    """
    looping = {}
    looping["text"] = looping
    assert notify.notify(looping, dry_run=True) is None
    nested = {"text": {"text": {"text": "HELP please"}}}
    result = notify.notify(nested, dry_run=True)
    assert result is not None
    assert result["text"] == "HELP please"


def test_bytes_text_is_decoded():
    """Bug found: bytes text was refused (positional bytes were treated
    as a path, kwargs bytes stringified to "b'HELP ...'"), so a HELP ask
    read as bytes never got through.
    """
    result = notify.notify(b"HELP please", dry_run=True)
    assert result is not None
    assert result["text"] == "HELP please"
    result = notify.notify(text=bytearray(b"HELP please"), dry_run=True)
    assert result is not None
    assert result["text"] == "HELP please"


def test_string_payload_is_treated_as_text():
    """Bug found: notify(payload="HELP please") returned None because a
    string payload was excluded from rendering and no text remained.
    """
    result = notify.notify(payload="HELP please", dry_run=True)
    assert result is not None
    assert result["text"] == "HELP please"
    assert notify.notify(payload="DONE the work", dry_run=True) is None


def test_non_dict_payload_is_wrapped_not_a_crash():
    """Bug found: payload=123 (or a list, or any non-dict) raised
    TypeError from dict(provided_payload) in _render_payload.
    """
    result = notify.notify("HELP please", payload=123, dry_run=True)
    assert result is not None
    assert result["text"] == "HELP please"
    assert result["payload"] == 123
    result = notify.notify("HELP please", payload=[1, 2], dry_run=True)
    assert result is not None
    assert result["payload"] == [1, 2]
    # A non-dict payload with no ask anywhere is refused, not a crash.
    assert notify.notify(payload=123, dry_run=True) is None


def test_empty_and_wrong_typed_path_means_no_file_sink(tmp_path, monkeypatch):
    """Bug found: path="" raised IsADirectoryError (Path("") is "."),
    and path=123 or a bytes path was swapped into the payload slot by
    the file sink, creating a stray file named str(payload) in the
    working directory. Bad paths now simply mean "no file sink".
    """
    monkeypatch.chdir(tmp_path)
    for bad_path in ("", "   ", 123, object(), ["out.json"]):
        result = notify.notify("HELP please", path=bad_path)
        assert result is not None
        assert result["text"] == "HELP please"
    assert list(tmp_path.iterdir()) == []


def test_bytes_path_writes_the_named_file(tmp_path, monkeypatch):
    """Bug found: a bytes path reached the file sink in the payload
    position and wrote the payload as a file named "b'out.json'"
    content inverted; the bytes are now decoded to the intended path.
    """
    monkeypatch.chdir(tmp_path)
    result = notify.notify("HELP please", path=b"out.json")
    assert result is not None
    assert [p.name for p in tmp_path.iterdir()] == ["out.json"]
    written = json.loads((tmp_path / "out.json").read_text(encoding="utf-8"))
    assert written["text"] == "HELP please"


def test_empty_and_wrong_typed_url_never_reaches_transport():
    """Bug found: webhook_url=12345 was handed through argument
    swapping to the transport and came back as a result wrapping the
    integer; webhook_url="" was called as a real URL. Both now mean
    "no webhook sink" and the transport is never touched.
    """
    calls = []
    spy = _spy_transport(calls)
    for bad_url in ("", "   ", 12345, object()):
        result = notify.notify("HELP please", webhook_url=bad_url, transport=spy)
        assert result is not None
        assert result["text"] == "HELP please"
    result = notify.notify("HELP please", sink="webhook", transport=spy)
    assert result is not None
    assert calls == []


def test_bytes_url_is_decoded_and_reaches_transport():
    """Bug found: a bytes webhook URL reached the transport as bytes
    instead of the address string. It is now decoded like bytes text.
    """
    calls = []
    result = notify.notify(
        "HELP please",
        webhook_url=b"http://example.com/hook",
        transport=_spy_transport(calls),
    )
    assert result is not None
    assert len(calls) == 1
    assert calls[0][1] == "http://example.com/hook"
    assert json.loads(calls[0][3].decode("utf-8"))["text"] == "HELP please"


def test_unwritable_file_target_does_not_crash(tmp_path):
    """Bug found: a path that is a directory, whose parent is a file,
    or whose name is too long raised OSError out of notify (the file
    fallback was unguarded). The payload is returned instead, exactly
    as a failed webhook dispatch already behaved.
    """
    blocker = tmp_path / "blocker"
    blocker.write_text("x", encoding="utf-8")
    for bad_path in (tmp_path, blocker / "out.json", tmp_path / ("x" * 300 + ".json")):
        result = notify.notify("HELP please", path=str(bad_path))
        assert result is not None
        assert result["text"] == "HELP please"


def test_injected_file_io_failure_does_not_crash(tmp_path, monkeypatch):
    """Bug found: if every file-sink function raised and the fallback
    writer raised too, the exception escaped notify. Injected here by
    replacing both layers with raisers.
    """
    def raiser(*args, **kwargs):
        raise OSError("injected io failure")

    fake_sink = SimpleNamespace(
        write=raiser, save=raiser, write_notice=raiser, append=raiser, dump=raiser
    )
    monkeypatch.setattr(notify, "_notice_file_mod", fake_sink)
    monkeypatch.setattr(notify, "_write_file_fallback", raiser)
    target = tmp_path / "out.json"
    result = notify.notify("HELP please", path=str(target))
    assert result is not None
    assert result["text"] == "HELP please"
    assert not target.exists()


def test_fallback_writer_used_when_notice_file_unavailable(tmp_path, monkeypatch):
    monkeypatch.setattr(notify, "_notice_file_mod", None)
    target = tmp_path / "nested" / "out.json"
    result = notify.notify("HELP please", path=str(target))
    assert result is not None
    written = json.loads(target.read_text(encoding="utf-8"))
    assert written["text"] == "HELP please"


def test_non_json_payload_values_are_written_safely(tmp_path):
    """Bug found: a payload value such as a set, bytes, or an object
    whose str() raises crashed the fallback writer with TypeError
    (json has no default=). Values now degrade to a placeholder string.
    """
    set_path = tmp_path / "set.json"
    result = notify.notify("HELP please", payload={"x": {1, 2}}, path=str(set_path))
    assert result is not None
    written = json.loads(set_path.read_text(encoding="utf-8"))
    assert written["text"] == "HELP please"
    assert "1" in str(written["x"])

    bad_path = tmp_path / "bad.json"
    result = notify.notify("HELP please", payload={"x": _BadStr()}, path=str(bad_path))
    assert result is not None
    written = json.loads(bad_path.read_text(encoding="utf-8"))
    assert written["text"] == "HELP please"
    assert "unserializable" in written["x"]


def test_circular_payload_file_write_does_not_crash(tmp_path):
    """Bug found: a circular payload raised ValueError ("Circular
    reference detected") from json.dumps in the fallback writer. The
    file now holds the repr instead and notify returns the payload.
    """
    circular = {}
    circular["self"] = circular
    target = tmp_path / "circ.json"
    result = notify.notify("HELP please", payload=circular, path=str(target))
    assert result is not None
    assert result["text"] == "HELP please"
    assert "self" in target.read_text(encoding="utf-8")


def test_transport_failure_is_swallowed_and_file_still_written(tmp_path):
    calls = []

    def broken_transport(method, url, headers, body):
        calls.append(url)
        raise ConnectionError("network down")

    target = tmp_path / "out.json"
    result = notify.notify(
        "HELP please",
        webhook_url="http://example.com/hook",
        path=str(target),
        transport=broken_transport,
    )
    assert result is not None
    assert result["text"] == "HELP please"
    assert len(calls) == 1
    assert target.exists()


def test_non_callable_transport_does_not_crash():
    for bad_transport in ("nope", 42, object()):
        result = notify.notify(
            "HELP please",
            webhook_url="http://example.com/hook",
            transport=bad_transport,
        )
        assert result is not None
        assert result["text"] == "HELP please"


def test_webhook_module_failure_falls_back_to_transport(monkeypatch):
    def raiser(*args, **kwargs):
        raise OSError("injected webhook failure")

    fake = SimpleNamespace(
        send=raiser, post=raiser, deliver=raiser, dispatch=raiser, run=raiser
    )
    monkeypatch.setattr(notify, "_webhook_mod", fake)
    calls = []
    result = notify.notify(
        "HELP please",
        webhook_url="http://example.com/hook",
        transport=_spy_transport(calls),
    )
    assert result is not None
    assert len(calls) == 1
    assert calls[0][1] == "http://example.com/hook"
    assert json.loads(calls[0][3].decode("utf-8"))["text"] == "HELP please"


def test_unicode_text_and_path_round_trip(tmp_path):
    target = tmp_path / "café-☃.json"
    text = "HELP café ☃ 😀 please"
    result = notify.notify(text, path=str(target))
    assert result is not None
    written = json.loads(target.read_text(encoding="utf-8"))
    assert written["text"] == text
    assert written["content"] == text


def test_very_long_text_is_preserved():
    text = "HELP " + "please review this row " * 2000
    result = notify.notify(text, dry_run=True)
    assert result is not None
    assert result["text"] == text
    assert len(result["text"]) > 40000


def test_windows_style_path_does_not_crash(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    result = notify.notify("HELP please", path=r"sub\win.json")
    assert result is not None
    assert result["text"] == "HELP please"
    # On POSIX the backslashes are filename characters; on Windows they
    # are separators. Either way exactly one notice file was written.
    candidates = [tmp_path / r"sub\win.json", tmp_path / "sub" / "win.json"]
    written = [c for c in candidates if c.exists()]
    assert len(written) == 1
    assert json.loads(written[0].read_text(encoding="utf-8"))["text"] == "HELP please"


def test_dry_run_string_spellings(tmp_path):
    """Bug found: dry_run="false" was treated as True by bool(), so the
    notice silently went nowhere. Common string spellings now parse.
    """
    sent_path = tmp_path / "sent.json"
    result = notify.notify("HELP please", path=str(sent_path), dry_run="false")
    assert result is not None
    assert sent_path.exists()

    dry_path = tmp_path / "dry.json"
    result = notify.notify("HELP please", path=str(dry_path), dry_run="true")
    assert result is not None
    assert result["text"] == "HELP please"
    assert not dry_path.exists()


def test_ask_word_boundary_values():
    result = notify.notify("HELP", dry_run=True)
    assert result is not None
    assert result["text"] == "HELP"
    # "HELP ok" is a bare acknowledgement after the ask word: refused.
    assert notify.notify("HELP ok", dry_run=True) is None


def test_wrong_typed_mode_and_sink_still_deliver(tmp_path):
    target = tmp_path / "out.json"
    result = notify.notify("HELP please", path=str(target), mode=123, sink=object())
    assert result is not None
    assert target.exists()
    calls = []
    result = notify.notify(
        "HELP please",
        webhook_url="http://example.com/hook",
        sink="WEBHOOK",
        transport=_spy_transport(calls),
    )
    assert result is not None
    assert len(calls) == 1


def test_notifier_with_wrong_typed_targets(tmp_path, monkeypatch):
    """Bug found: Notifier(path="") crashed with IsADirectoryError on
    notify, and Notifier(webhook_url=12345) reached the transport with
    swapped arguments. The class shares _normalize_args, so the same
    cleaning applies; bytes targets are decoded instead.
    """
    monkeypatch.chdir(tmp_path)
    result = notify.Notifier(path="").notify("HELP please")
    assert result is not None
    assert result["text"] == "HELP please"

    calls = []
    result = notify.Notifier(
        webhook_url=12345, transport=_spy_transport(calls)
    ).notify("HELP please")
    assert result is not None
    assert result["text"] == "HELP please"
    assert calls == []

    result = notify.Notifier(path=123).notify("HELP please")
    assert result is not None
    assert list(tmp_path.iterdir()) == []

    result = notify.Notifier(path=b"bytes.json").notify("HELP please")
    assert result is not None
    assert (tmp_path / "bytes.json").exists()


def test_unknown_kwargs_are_ignored(tmp_path):
    target = tmp_path / "out.json"
    result = notify.notify(
        "HELP please", path=str(target), totally_unknown=_BadStr()
    )
    assert result is not None
    assert target.exists()


@pytest.mark.parametrize("value", [None, "", "   ", 0, False])
def test_disallowed_or_empty_values_return_none(value):
    assert notify.notify(value, dry_run=True) is None
