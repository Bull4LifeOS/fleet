"""Extra hostile-input tests for superleader.notify.

Complements tests/test_notify_edge.py: the value here is objects whose
own dunder methods raise (a ``__bool__``, a ``str`` subclass whose
``strip``/``lower``/``startswith`` raises, a ``bytes`` subclass whose
``decode`` raises, dict subclasses whose ``__contains__``/``get``/``keys``
raise, and a path-like whose ``__fspath__`` returns a hostile string).
None of them may crash the outbound path; a value the code cannot read
is treated as "no text / no target" and the call still returns.
"""

import json
from types import SimpleNamespace

from superleader import notify


class BadBool:
    """An object whose truthiness check raises."""

    def __bool__(self):
        raise RuntimeError("bad bool")


class BadStr(str):
    """A string whose common string methods raise."""

    def strip(self, *args, **kwargs):
        raise RuntimeError("bad strip")

    def lower(self, *args, **kwargs):
        raise RuntimeError("bad lower")

    def startswith(self, *args, **kwargs):
        raise RuntimeError("bad startswith")


class BadBytes(bytes):
    """Bytes whose decode raises instead of returning a str."""

    def decode(self, *args, **kwargs):
        raise RuntimeError("bad decode")


class BadContainsDict(dict):
    """A dict whose membership test raises."""

    def __contains__(self, key):
        raise RuntimeError("bad contains")


class BadGetDict(dict):
    """A dict whose ``get`` raises while membership works."""

    def get(self, key, default=None):
        raise RuntimeError("bad get")


class BadKeysDict(dict):
    """A dict that refuses to be copied through ``keys``."""

    def keys(self):
        raise RuntimeError("bad keys")


class BadEq:
    """An object whose equality comparison raises."""

    def __eq__(self, other):
        raise RuntimeError("bad eq")

    __hash__ = None


class BadRawPath:
    """A path-like whose ``__fspath__`` raises."""

    def __fspath__(self):
        raise RuntimeError("bad fspath")


class BadRawStrPath:
    """A path-like that returns a string whose ``strip`` raises."""

    def __fspath__(self):
        return BadStr("out.json")


def _spy_transport(calls):
    def transport(method, url, headers, body):
        calls.append((method, url, headers, body))
        return 200, b""

    return transport


def test_dry_run_flag_whose_bool_raises_does_not_crash():
    result = notify.notify("HELP please", dry_run=BadBool())
    assert result is not None
    assert result["text"] == "HELP please"


def test_url_whose_strip_raises_is_copied_to_plain_text_and_sent():
    calls = []
    result = notify.notify(
        "HELP please",
        webhook_url=BadStr("http://example.com/hook"),
        transport=_spy_transport(calls),
    )
    assert result is not None
    assert result["text"] == "HELP please"
    assert len(calls) == 1
    assert calls[0][1] == "http://example.com/hook"


def test_path_whose_strip_raises_is_copied_to_plain_text_and_written(
    tmp_path, monkeypatch
):
    monkeypatch.chdir(tmp_path)
    result = notify.notify("HELP please", path=BadStr("out.json"))
    assert result is not None
    assert result["text"] == "HELP please"
    written = json.loads((tmp_path / "out.json").read_text(encoding="utf-8"))
    assert written["text"] == "HELP please"


def test_sink_whose_lower_raises_does_not_crash():
    result = notify.notify("HELP please", sink=BadStr("webhook"), dry_run=True)
    assert result is not None
    assert result["text"] == "HELP please"


def test_sink_whose_equality_raises_does_not_crash():
    result = notify.notify("HELP please", sink=BadEq(), dry_run=True)
    assert result is not None
    assert result["text"] == "HELP please"


def test_dict_whose_membership_or_get_raises_reads_as_no_text():
    for value in (
        BadContainsDict({"text": "HELP please"}),
        BadGetDict({"text": "HELP please"}),
    ):
        assert notify.notify(value, dry_run=True) is None


def test_payload_dict_whose_keys_raise_is_wrapped_not_a_crash():
    result = notify.notify(
        "HELP please", payload=BadKeysDict({"a": 1}), dry_run=True
    )
    assert result is not None
    assert result["text"] == "HELP please"


def test_bytes_whose_decode_raises_as_positional_text_does_not_crash():
    result = notify.notify(BadBytes(b"HELP please"), dry_run=True)
    assert result is not None
    assert result["text"] == "HELP please"


def test_second_positional_whose_startswith_raises_does_not_crash():
    result = notify.notify(
        "HELP please", BadStr("http://example.com/hook"), dry_run=True
    )
    assert result is not None
    assert result["text"] == "HELP please"


def test_path_like_whose_fspath_raises_means_no_file_sink(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    result = notify.notify("HELP please", path=BadRawPath())
    assert result is not None
    assert result["text"] == "HELP please"
    assert list(tmp_path.iterdir()) == []


def test_path_like_returning_hostile_string_is_copied_and_written(
    tmp_path, monkeypatch
):
    monkeypatch.chdir(tmp_path)
    result = notify.notify("HELP please", path=BadRawStrPath())
    assert result is not None
    assert result["text"] == "HELP please"
    written = json.loads((tmp_path / "out.json").read_text(encoding="utf-8"))
    assert written["text"] == "HELP please"


def test_hostile_string_text_without_notice_module_does_not_crash(monkeypatch):
    """The degraded plain-payload path calls ``str.strip`` on the body."""
    monkeypatch.setattr(notify, "_notice_mod", None)
    result = notify.notify(text=BadStr("HELP please"), dry_run=True)
    assert result is not None
    assert result["text"] == "HELP please"


def test_hostile_string_payload_without_notice_module_does_not_crash(monkeypatch):
    monkeypatch.setattr(notify, "_notice_mod", None)
    result = notify.notify(payload=BadStr("HELP please"), dry_run=True)
    assert result is not None
    assert result["text"] == "HELP please"


def test_hostile_url_with_notice_file_module_still_writes(tmp_path, monkeypatch):
    """A bad webhook address must not stop a good file sink."""
    monkeypatch.setattr(notify, "_notice_file_mod", None)
    target = tmp_path / "out.json"
    result = notify.notify(
        "HELP please",
        webhook_url=BadStr("not a url"),
        path=str(target),
    )
    assert result is not None
    written = json.loads(target.read_text(encoding="utf-8"))
    assert written["text"] == "HELP please"


def test_raising_transport_and_raising_file_sink_still_return_payload(
    tmp_path, monkeypatch
):
    calls = []

    def broken_transport(method, url, headers, body):
        calls.append(url)
        raise ConnectionError("network down")

    def raiser(*args, **kwargs):
        raise OSError("injected io failure")

    monkeypatch.setattr(
        notify, "_notice_file_mod", SimpleNamespace(write=raiser, save=raiser)
    )
    monkeypatch.setattr(notify, "_write_file_fallback", raiser)
    result = notify.notify(
        "HELP please",
        webhook_url="http://example.com/hook",
        path=str(tmp_path / "out.json"),
        transport=broken_transport,
    )
    assert result is not None
    assert result["text"] == "HELP please"
    assert calls == ["http://example.com/hook"]
    assert not (tmp_path / "out.json").exists()
