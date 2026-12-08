"""Edge-case tests for superleader.notice_batch (SL-H hardening).

These pin behaviour on the messy input a lead will realistically feed
the kit: empty/missing boards, wrong types, unicode, Windows paths,
cyclic structures, failing iterators, and notifiers whose transport
(network/file) fails. No test touches the network, a subprocess, or
the filesystem -- every transport is an injected fake.

Tests that found a bug in the original module say so in their docstring.
"""

from pathlib import PureWindowsPath
import types

import pytest

from superleader import dm_rules, notice_batch


def ok_notifier(item=None, dry_run=False, **kwargs):
    """Fake notifier that always succeeds and records nothing."""
    return {"ok": True, "sent": not dry_run}


def test_empty_and_missing_input():
    """None, no argument and [] are an empty batch; a lone "" is rejected."""
    for res in (notice_batch.send(), notice_batch.send(None),
                notice_batch.send([], dry_run=True)):
        assert len(res) == 0
        assert res.sent == 0
        assert res.rejected == 0
        assert res.total == 0
        assert res["sent"] == 0

    res = notice_batch.send(["", "HELP x"], dry_run=True)
    assert res.total == 2
    assert res.rejected == 1
    assert res.sent == 1
    assert res[0]["status"] == "rejected"
    assert res[0]["text"] == ""


def test_wrong_types_are_single_rejected_items():
    """Non-iterables and scalar items become one rejected item each, never a crash."""
    for value, text in ((123, "123"), (True, "True"), (4.5, "4.5")):
        res = notice_batch.send(value, notifier=ok_notifier)
        assert res.total == 1
        assert res[0]["text"] == text
        assert res[0]["allowed"] is False
        assert res.sent == 0

    res = notice_batch.send([None, 123, "HELP x"], notifier=ok_notifier)
    assert res.total == 3
    assert res.rejected == 2
    assert res.sent == 1
    assert res[0]["text"] == ""


def test_bytes_input_is_one_notice_not_ints():
    """Found a bug: list(b"HELP x") iterated bytes into per-byte integers.

    A bytes/bytearray notice (top-level, in a list, or as a dict value)
    is one notice, decoded as UTF-8 with replacement for bad bytes.
    """
    res = notice_batch.send(b"HELP x", dry_run=True)
    assert res.total == 1
    assert res[0]["text"] == "HELP x"
    assert res.sent == 1

    res = notice_batch.send(
        [b"HELP a", bytearray(b"HELP b"), {"text": b"HELP c"}],
        notifier=ok_notifier)
    assert res.total == 3
    assert res.sent == 3
    assert [r["text"] for r in res] == ["HELP a", "HELP b", "HELP c"]

    res = notice_batch.send([b"HELP \xff\xfe"], notifier=ok_notifier)
    assert res.total == 1
    assert res[0]["text"].startswith("HELP ")
    assert res.sent == 1


def test_unicode_long_and_control_strings():
    """Unicode, emoji, combining marks, lone surrogates, NULs and very long
    strings pass through as text and do not crash classification/dispatch."""
    long_text = "HELP " + ("word " * 2000)
    items = [
        "HELP üñïçødé — ünïcode",
        "HELP emoji \U0001f600 and combining e\u0301",
        "HELP rtl مرحبا",
        "HELP surrogate \ud800 mark",
        "HELP nul\x00byte inside",
        long_text,
    ]
    seen = []

    def recording(item, dry_run=False, **kwargs):
        seen.append(item)
        return {"ok": True}

    res = notice_batch.send(items, notifier=recording)
    assert res.total == len(items)
    assert res.sent == len(items)
    assert seen == items
    assert res[5]["text"] == long_text
    assert "\x00" in res[4]["text"]


def test_windows_style_paths():
    """Windows paths (strings, PureWindowsPath, dict/option values) are
    preserved verbatim and never crash or get mangled by POSIX handling."""
    res = notice_batch.send(r"C:\Users\someone\HELP x", dry_run=True)
    assert res.total == 1
    assert res[0]["text"] == r"C:\Users\someone\HELP x"
    assert res.rejected == 1  # first token is the path, not an ask word

    res = notice_batch.send([PureWindowsPath(r"C:\notes\HELP x")],
                            dry_run=True)
    assert res.total == 1
    assert res[0]["text"] == r"C:\notes\HELP x"
    assert res.rejected == 1

    seen = []

    def recording(item, **kwargs):
        seen.append((item, kwargs))
        return {"ok": True}

    notice = {"text": "HELP write it", "path": r"C:\tmp\out\file.txt"}
    res = notice_batch.send([notice], notifier=recording,
                            path=r"D:\logs\notice.txt")
    assert res.sent == 1
    assert seen[0][0]["path"] == r"C:\tmp\out\file.txt"
    assert seen[0][1]["path"] == r"D:\logs\notice.txt"


def test_notifier_network_and_io_failures_do_not_crash_batch():
    """Found a bug: a notifier raising ConnectionError/OSError produced an
    error item that the batch counts still reported as ``sent``.

    The module makes no network/subprocess/file calls itself; the
    injected notifier is the transport, so faking its failures here
    covers the I/O-failure path. One failure must not abort the batch.
    """
    def flaky(item, dry_run=False, **kwargs):
        if "down" in str(item):
            raise ConnectionError("network unreachable (fake)")
        if "disk" in str(item):
            raise OSError("disk full (fake)")
        return {"ok": True}

    res = notice_batch.send(
        ["HELP down now", "HELP ok one", "HELP disk fail", "HELP ok two"],
        notifier=flaky)
    assert [r["status"] for r in res] == ["error", "sent", "error", "sent"]
    assert res[0]["ok"] is False
    assert res[0]["sent"] is False
    assert "network unreachable" in res[0]["error"]
    assert res.sent == 2
    assert res.rejected == 0
    assert res.failed == 2
    assert res.total == 4
    assert res.sent + res.failed == res.total


def test_notifier_reporting_failure_is_not_counted_as_sent():
    """Found a bug: {"ok": False} / {"sent": False} / False returns were
    marked status "sent" and counted in the batch ``sent`` total.

    The exception is a dry run, where {"dry_run": True, "sent": False}
    is the normal would-send report and still counts as would-send.
    """
    for result in ({"ok": False}, {"ok": False, "why": "nope"},
                   {"sent": False}, False):
        res = notice_batch.send(["HELP x"], notifier=lambda *a, **k: result)
        assert res[0]["status"] == "error"
        assert res[0]["ok"] is False
        assert res[0]["sent"] is False
        assert res.sent == 0
        assert res.failed == 1

    res = notice_batch.send(
        ["HELP x"], dry_run=True,
        notifier=lambda *a, **k: {"dry_run": True, "sent": False})
    assert res[0]["status"] == "dry_run"
    assert res.sent == 1  # would_send


def test_notifier_internal_typeerror_is_called_exactly_once():
    """Found a bug: trial-and-error dispatch could not distinguish a
    signature TypeError from a TypeError raised inside the notifier,
    so such a notifier was invoked 8 times for one notice.
    """
    calls = []

    def buggy(item, dry_run=False, **kwargs):
        calls.append(item)
        raise TypeError("internal bug (fake)")

    res = notice_batch.send(["HELP x"], notifier=buggy)
    assert calls == ["HELP x"]
    assert res[0]["status"] == "error"
    assert "internal bug" in res[0]["error"]
    assert res.sent == 0


def test_notifier_calling_conventions_still_work():
    """Positional, keyword-only, **kwargs-only, bound-method and
    module-like notifiers each receive exactly one call per notice."""
    seen = []

    def pos_only(text):
        seen.append(("pos", text))
        return {"ok": True}

    def kw_only(*, text, dry_run=False):
        seen.append(("kw", text, dry_run))
        return {"ok": True}

    def kwargs_only(**kwargs):
        seen.append(("kwargs", kwargs.get("text"), kwargs.get("dry_run")))
        return {"ok": True}

    class Sender:
        def notify(self, item, dry_run=False):
            seen.append(("bound", item))
            return {"ok": True}

    module_fake = types.ModuleType("fake_notifier")
    module_fake.notify = lambda item, **k: seen.append(("mod", item)) or {"ok": True}

    for notifier in (pos_only, kw_only, kwargs_only, Sender().notify, module_fake):
        res = notice_batch.send(["HELP x"], notifier=notifier)
        assert res.sent == 1
        assert res[0]["status"] == "sent"

    assert ("kw", "HELP x", False) in seen
    assert ("kwargs", "HELP x", False) in seen
    # An options key colliding with the positional parameter name must
    # not cause a duplicate-argument failure.
    res = notice_batch.send(["HELP x"], notifier=lambda item, **k: {"ok": True},
                            item="must-not-duplicate")
    assert res.sent == 1


def test_cyclic_and_deeply_nested_dicts():
    """Found a bug: recursive _text_of raised RecursionError on cyclic
    or very deeply nested payload dicts, crashing the whole batch."""
    cyclic = {}
    cyclic["payload"] = cyclic

    res = notice_batch.send([cyclic, "HELP fine"], dry_run=True)
    assert res.total == 2
    assert res[0]["allowed"] is False
    assert res[1]["allowed"] is True
    assert res.sent == 1

    deep = "HELP at the bottom"
    for _ in range(2000):
        deep = {"payload": deep}
    res = notice_batch.send([deep], notifier=ok_notifier)
    assert res[0]["text"] == "HELP at the bottom"
    assert res.sent == 1

    deep_text = "HELP nested"
    for _ in range(500):
        deep_text = {"text": deep_text}
    res = notice_batch.send([deep_text], notifier=ok_notifier)
    assert res[0]["text"] == "HELP nested"
    assert res.sent == 1


def test_raising_iterator_yields_partial_batch():
    """Found a bug: list(notices) propagated an iterator's mid-stream
    failure (and lost the items already yielded). The items seen before
    the failure are processed; an un-iterable iterator factory is empty.
    """
    def bad_gen():
        yield "HELP first"
        raise RuntimeError("iterator blew up (fake)")

    res = notice_batch.send(bad_gen(), notifier=ok_notifier)
    assert res.total == 1
    assert res.sent == 1

    class BadIterable:
        def __iter__(self):
            raise RuntimeError("cannot iterate (fake)")

    res = notice_batch.send(BadIterable(), notifier=ok_notifier)
    assert res.total == 0
    assert res.sent == 0


def test_hostile_objects_do_not_crash_batch():
    """Found a bug (several): objects whose __str__/get/strip/__getattr__
    raise crashed _text_of, dm_rules classification, or notifier
    resolution. Each bad item is rejected/skipped; the batch continues.
    """
    class BadStr:
        def __str__(self):
            raise RuntimeError("bad str (fake)")

    class BadDict(dict):
        def get(self, key, default=None):
            raise RuntimeError("bad get (fake)")

    class EvilStr(str):
        def strip(self, *args, **kwargs):
            raise RuntimeError("evil strip (fake)")

        def __str__(self):
            raise RuntimeError("evil __str__ (fake)")

    class EvilModule:
        def __getattr__(self, name):
            raise RuntimeError("evil getattr (fake)")

    res = notice_batch.send([BadStr(), "HELP x"], notifier=ok_notifier)
    assert res.total == 2
    assert res.rejected == 1
    assert res.sent == 1

    res = notice_batch.send([BadDict(text="HELP x"), "HELP y"],
                            notifier=ok_notifier)
    assert res.total == 2
    assert res.sent == 1

    # A str subclass with hostile overrides still carries its value.
    res = notice_batch.send([EvilStr("HELP x")], notifier=ok_notifier)
    assert res[0]["text"] == "HELP x"
    assert type(res[0]["text"]) is str
    assert res.sent == 1

    # A notifier object that raises on any attribute probe is treated
    # as unavailable (dry-run would-send), not as a crash.
    res = notice_batch.send(["HELP x"], notifier=EvilModule(), dry_run=True)
    assert res[0]["status"] == "dry_run"
    assert res.sent == 1


def test_classify_failure_rejects_one_item_not_batch(monkeypatch):
    """Found a bug: dm_rules.classify raising aborted send() entirely.
    Now that one item is rejected (never sent unclassified) and the
    rest of the batch proceeds."""
    original = dm_rules.classify

    def exploding(text):
        if "boom" in str(text):
            raise RuntimeError("classifier blew up (fake)")
        return original(text)

    monkeypatch.setattr(dm_rules, "classify", exploding)
    res = notice_batch.send(["HELP boom now", "HELP fine"],
                            notifier=ok_notifier)
    assert res.total == 2
    assert res[0]["allowed"] is False
    assert res[0]["status"] == "rejected"
    assert "classifier blew up" in res[0]["why"]
    assert res.sent == 1


def test_dict_items_text_keys_and_wrong_value_types():
    """Text-key lookup order is preserved, nested payloads unwrap, and
    non-string scalar values fall back to the stringified dict."""
    res = notice_batch.send(
        [{"message": "HELP via message"},
         {"text": None, "message": "HELP second key"},
         {"payload": {"text": "HELP nested"}},
         {"text": 123},
         {"unknown": "HELP unreachable"}],
        notifier=ok_notifier)
    assert [r["text"] for r in res[:3]] == [
        "HELP via message", "HELP second key", "HELP nested"]
    assert res.sent == 3
    assert res.rejected == 2


def test_boundary_values():
    """Boundary lengths: bare ask word, single characters, and a long
    key-like token (rejected by dm_rules as secret-looking)."""
    res = notice_batch.send(["HELP", "H", "", "HELP " + "a" * 100],
                            dry_run=True)
    assert res.total == 4
    assert res[0]["allowed"] is True   # bare "HELP" is an ask
    assert res[1]["allowed"] is False
    assert res[2]["allowed"] is False
    assert res[3]["allowed"] is False  # key-like token
    assert res.sent == 1
    assert res.rejected == 3


def test_dry_run_and_truthy_dry_run_flag():
    """Dry run reports would-send without marking items sent, passes
    dry_run=True to the notifier, and coerces truthy flags to bool."""
    seen = []

    def recording(item, dry_run=False, **kwargs):
        seen.append(dry_run)
        return {"ok": True, "sent": True}

    res = notice_batch.send(["HELP x", "HELP y"], notifier=recording,
                            dry_run=True)
    assert seen == [True, True]
    assert all(r["sent"] is False for r in res)
    assert all(r["status"] == "dry_run" for r in res)
    assert res.sent == 2  # would-send count
    assert res["would_send"] == 2
    assert res.dry_run is True

    res = notice_batch.send(["HELP x"], dry_run="yes")
    assert res[0]["dry_run"] is True
    assert res.dry_run is True


def test_missing_or_noncallable_notifier_falls_back():
    """A non-callable notifier is treated as no notifier: dry-run
    reports would-send, a real run reports the historical sent stub."""
    for notifier in (123, object()):
        res = notice_batch.send(["HELP x"], notifier=notifier, dry_run=True)
        assert res[0]["status"] == "dry_run"
        assert res.sent == 1
        res = notice_batch.send(["HELP x"], notifier=notifier)
        assert res[0]["status"] == "sent"
        assert res.sent == 1


def test_batch_result_aggregation_and_empty_construction():
    """Found a bug: BatchResult(None, None, ...) propagated None counts,
    and send() had no separate failed count. Counts now degrade to 0
    and sent + failed == total; mapping-style access still works."""
    empty = notice_batch.BatchResult(None, None, None, None, None, False)
    assert list(empty) == []
    assert empty.sent == 0
    assert empty.rejected == 0
    assert empty.failed == 0
    assert empty.total == 0
    assert empty.get("missing", "fallback") == "fallback"
    assert empty[0:0] == []

    def flaky(item, **kwargs):
        if "down" in str(item):
            raise OSError("fake io failure")
        return {"ok": True}

    res = notice_batch.send(["HELP down", "DONE old", "HELP up"],
                            notifier=flaky)
    assert res.sent == 1
    assert res.rejected == 1
    assert res.failed == 2
    assert res["failed"] == 2
    assert res.sent + res.failed == res.total == 3
    assert res["sent_count"] == 1
    assert res["rejected_count"] == 1


def test_options_are_forwarded_exactly_once():
    """Extra options reach the notifier once per allowed item and not
    at all for rejected items."""
    calls = []

    def recording(item, dry_run=False, **kwargs):
        calls.append((item, dry_run, kwargs))
        return {"ok": True}

    res = notice_batch.send(["HELP x", "DONE skip me", "HELP y"],
                            notifier=recording, channel="ops",
                            path=r"C:\tmp\notice.txt")
    assert res.sent == 2
    assert len(calls) == 2
    assert calls[0][2]["channel"] == "ops"
    assert calls[0][2]["path"] == r"C:\tmp\notice.txt"
    assert calls[0][1] is False
