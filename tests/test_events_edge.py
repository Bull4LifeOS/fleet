"""Edge-case hardening tests for superleader.events.

These pin how the shared event log behaves on the messy input a new user
feeds it: missing/empty files, wrong types, unicode and very long strings,
Windows-style paths and line endings, and injected I/O failures (faked via
monkeypatch -- the module makes no network or subprocess calls, and nothing
here sleeps or touches the network).
"""

import json
import os
from pathlib import Path

import pytest

from superleader import events


# --- paths: expansion, styles, and bad path values -----------------------


def test_tilde_path_append_and_read_agree(tmp_path, monkeypatch):
    """Bug found: append expanded ``~`` only for mkdir then opened the literal
    "~/..." path, while read never expanded -- a ``~/`` log raised
    FileNotFoundError on append and was invisible to read."""
    home = tmp_path / "home"
    home.mkdir()
    work = tmp_path / "work"
    work.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    monkeypatch.chdir(work)

    events.append("~/events.jsonl", "note", "a", t=1)

    assert (home / "events.jsonl").exists()
    assert not (work / "~").exists()
    assert events.read("~/events.jsonl") == [
        {"t": 1, "agent": "a", "kind": "note", "row": None}
    ]


def test_windows_style_relative_path_round_trips(tmp_path, monkeypatch):
    """A backslash path separator must be interpreted by append and read
    identically (on POSIX it is a literal filename character; on Windows it
    is a separator) instead of crashing or splitting the log in two."""
    work = tmp_path / "work"
    work.mkdir()
    monkeypatch.chdir(work)

    win = r"sub\win.jsonl"
    events.append(win, "note", "a", t=1)
    events.append(win, "end", "a", t=2)

    assert [e["kind"] for e in events.read(win)] == ["note", "end"]
    assert len([p for p in work.rglob("*") if p.is_file()]) == 1


def test_bare_filename_in_current_directory(tmp_path, monkeypatch):
    """A bare filename has parent ``.``: no folder is created and the file
    lands in the current directory, readable by the same relative path."""
    monkeypatch.chdir(tmp_path)

    events.append("events.jsonl", "note", "a", t=1)

    assert (tmp_path / "events.jsonl").exists()
    assert events.read("events.jsonl") == [
        {"t": 1, "agent": "a", "kind": "note", "row": None}
    ]


def test_unicode_and_spaces_in_path(tmp_path):
    """Paths with spaces and non-ASCII characters round-trip unchanged."""
    p = tmp_path / "dir with space" / "üñí" / "événements.jsonl"
    p.parent.mkdir(parents=True)

    events.append(p, "note", "a", t=1)

    assert events.read(p) == [{"t": 1, "agent": "a", "kind": "note", "row": None}]


def test_path_wrong_types_raise_typeerror(tmp_path):
    """None/int/bytes/plain objects are programmer errors, not missing
    files: both functions raise TypeError (bytes paths already did, via
    Path, and keep doing so with a clearer message)."""
    for bad in (None, 123, b"/tmp/events.jsonl", object(), ["x"]):
        with pytest.raises(TypeError):
            events.append(bad, "note", "a", t=1)
        with pytest.raises(TypeError):
            events.read(bad)


def test_pathlike_returning_bytes_rejected(tmp_path):
    """A PathLike whose ``__fspath__`` returns bytes is a wrong type, not
    a usable path, for both functions."""

    class BytesPath(os.PathLike):
        def __fspath__(self):
            return b"events.jsonl"

    with pytest.raises(TypeError):
        events.append(BytesPath(), "note", "a", t=1)
    with pytest.raises(TypeError):
        events.read(BytesPath())


def test_empty_and_nul_paths_raise_valueerror(tmp_path):
    """Bug found: an empty path made append raise an obscure
    FileNotFoundError('') and made read silently return [] as if the log
    were merely missing, masking a configuration error. Both now raise
    ValueError saying what is wrong."""
    for bad in ("", "a\x00b"):
        with pytest.raises(ValueError):
            events.append(bad, "note", "a", t=1)
        with pytest.raises(ValueError):
            events.read(bad)


def test_append_to_directory_and_file_parent_raise_oserror(tmp_path):
    """Appending where no file can be created surfaces the OSError (the
    caller must know the event was lost), while reading such paths is a
    tolerant []."""
    with pytest.raises(OSError):
        events.append(tmp_path, "note", "a", t=1)

    blocker = tmp_path / "blocker"
    blocker.write_text("x", encoding="utf-8")
    with pytest.raises(OSError):
        events.append(blocker / "events.jsonl", "note", "a", t=1)
    assert events.read(blocker / "events.jsonl") == []


# --- reading damaged logs -------------------------------------------------


def test_read_missing_empty_and_blank_files(tmp_path):
    """Missing files, empty files, and files of only blank lines all read
    as an empty log rather than raising."""
    assert events.read(tmp_path / "nope.jsonl") == []
    assert events.read(tmp_path / "missing" / "nope.jsonl") == []

    empty = tmp_path / "empty.jsonl"
    empty.write_text("", encoding="utf-8")
    assert events.read(empty) == []

    blank = tmp_path / "blank.jsonl"
    blank.write_text("\n   \n\t\n", encoding="utf-8")
    assert events.read(blank) == []


def test_read_directory_yields_empty(tmp_path):
    """Reading a directory path is an unreadable log: []."""
    assert events.read(tmp_path) == []


def test_unencodable_path_reads_empty_but_append_raises(tmp_path, monkeypatch):
    """Bug found: a lone-surrogate path made read() raise UnicodeEncodeError
    instead of treating the log as unreadable. Read now yields [] like
    other unreadable paths, while append still surfaces the error.
    SURROGATE-PATH (12-19): on Windows the filesystem took the name, append
    wrote the file into the working folder (the repo root) and did not raise;
    the test now runs in its own folder and checks nothing was written."""
    monkeypatch.chdir(tmp_path)
    assert events.read("\ud800.jsonl") == []
    with pytest.raises(ValueError):
        events.append("\ud800.jsonl", "note", "a", t=1)
    assert list(tmp_path.iterdir()) == []


def test_invalid_utf8_line_skipped_valid_neighbours_kept(tmp_path):
    """Bug found: one line of invalid UTF-8 bytes raised UnicodeDecodeError
    out of read(), losing every valid event in the log. The bad line is now
    skipped like any other malformed line."""
    p = tmp_path / "events.jsonl"
    p.write_bytes(
        b'{"t": 1, "agent": "a", "kind": "note", "row": null}\n'
        b"\xff\xfe bad bytes \xc3\x28\n"
        b'{"t": 2, "agent": "b", "kind": "note", "row": null}\n'
    )

    assert [e["agent"] for e in events.read(p)] == ["a", "b"]


def test_bom_first_event_kept(tmp_path):
    """Bug found: a UTF-8 BOM (as Windows editors write) made the first
    line unparseable, silently dropping the first event. It is now
    tolerated."""
    p = tmp_path / "events.jsonl"
    p.write_bytes(
        b'\xef\xbb\xbf{"t": 1, "agent": "a", "kind": "note", "row": null}\n'
        b'{"t": 2, "agent": "b", "kind": "note", "row": null}\n'
    )

    assert [e["agent"] for e in events.read(p)] == ["a", "b"]


def test_crlf_and_cr_line_endings(tmp_path):
    """Windows CRLF files and old CR-only files read exactly like LF ones."""
    line = '{"t": 1, "agent": "a", "kind": "note", "row": null}'
    expected = [{"t": 1, "agent": "a", "kind": "note", "row": None}]
    for name, text in (
        ("lf.jsonl", line + "\n"),
        ("crlf.jsonl", line + "\r\n"),
        ("cr.jsonl", line + "\r"),
    ):
        p = tmp_path / name
        p.write_text(text, encoding="utf-8", newline="")
        assert events.read(p) == expected


def test_malformed_non_dict_and_partial_lines_skipped(tmp_path):
    """Blank, non-JSON, non-dict JSON, NUL-containing and truncated-final
    lines are all skipped; valid events around them survive in order."""
    p = tmp_path / "events.jsonl"
    p.write_bytes(
        b"\n"
        b"not json\n"
        b"[1, 2]\n"
        b'"a string"\n'
        b"123\n"
        b"null\n"
        b"true\n"
        b'{"t": 1, "agent": "a", "kind": "note", "row": null}\x00\n'
        b'{"t": 2, "agent": "b", "kind": "note", "row": null}\n'
        b'{"t": 3, "agent": "c", "ki'  # truncated: no trailing newline
    )

    assert [e["agent"] for e in events.read(p)] == ["b"]


def test_unparseable_deep_line_skipped(tmp_path, monkeypatch):
    """Bug found (defensive): a json.loads failure other than ValueError --
    RecursionError from a pathologically nested line -- aborted the whole
    read. Such a line is now skipped like any other malformed line."""
    p = tmp_path / "events.jsonl"
    p.write_text(
        '{"t": 1, "agent": "deep", "kind": "note", "row": null}\n'
        '{"t": 2, "agent": "b", "kind": "note", "row": null}\n',
        encoding="utf-8",
    )
    real_loads = json.loads

    def fake_loads(text, *args, **kwargs):
        if "deep" in text:
            raise RecursionError("injected nesting failure")
        return real_loads(text, *args, **kwargs)

    monkeypatch.setattr(events.json, "loads", fake_loads)

    assert [e["agent"] for e in events.read(p)] == ["b"]


# --- since filtering -------------------------------------------------------


def test_since_boundaries_are_inclusive_and_overflow_free(tmp_path):
    """since=0 still includes t=0, the boundary itself is inclusive,
    negative and very large values behave, and a huge int since compares
    exactly instead of overflowing through float()."""
    p = tmp_path / "events.jsonl"
    for t in (0, 10, 20):
        events.append(p, "note", "a", t=t)

    assert [e["t"] for e in events.read(p, since=0)] == [0, 10, 20]
    assert [e["t"] for e in events.read(p, since=10)] == [10, 20]
    assert [e["t"] for e in events.read(p, since=-5)] == [0, 10, 20]
    assert events.read(p, since=21) == []
    assert events.read(p, since=10**400) == []


def test_since_wrong_types_and_nonfinite_rejected(tmp_path):
    """Bug found: since="15" silently matched nothing, since=[1] likewise,
    since=True was treated as 1, and since=NaN matched everything -- all
    silently wrong answers. Bad since values now raise."""
    p = tmp_path / "events.jsonl"
    events.append(p, "note", "a", t=10)

    for bad in ("15", [1], True, False, object()):
        with pytest.raises(TypeError):
            events.read(p, since=bad)
    for bad in (float("nan"), float("inf"), float("-inf")):
        with pytest.raises(ValueError):
            events.read(p, since=bad)


def test_since_validated_even_when_file_missing(tmp_path):
    """A bad ``since`` is a programmer error and raises even when the log
    does not exist, instead of hiding behind the missing-file []."""
    with pytest.raises(TypeError):
        events.read(tmp_path / "nope.jsonl", since="15")


def test_unusable_t_in_file_skipped_only_when_filtering(tmp_path):
    """Bug found: with a since filter, a NaN ``t`` in the file always
    passed (NaN < since is False) and a boolean ``t`` counted as 1.
    Unusable timestamps are skipped when filtering, while an unfiltered
    read still returns every dict line verbatim."""
    p = tmp_path / "events.jsonl"
    p.write_text(
        '{"t": true, "agent": "bool", "kind": "note", "row": null}\n'
        '{"t": NaN, "agent": "nan", "kind": "note", "row": null}\n'
        '{"t": Infinity, "agent": "inf", "kind": "note", "row": null}\n'
        '{"t": "5", "agent": "str", "kind": "note", "row": null}\n'
        '{"t": [5], "agent": "list", "kind": "note", "row": null}\n'
        '{"agent": "missing", "kind": "note", "row": null}\n'
        '{"t": 0, "agent": "zero", "kind": "note", "row": null}\n'
        '{"t": 5, "agent": "five", "kind": "note", "row": null}\n',
        encoding="utf-8",
    )

    assert len(events.read(p)) == 8
    assert [e["agent"] for e in events.read(p, since=0)] == ["zero", "five"]
    assert [e["agent"] for e in events.read(p, since=5)] == ["five"]


def test_huge_int_t_in_file_compares_without_overflow(tmp_path):
    """A 401-digit integer t in the log compares exactly against since
    instead of overflowing a float conversion."""
    p = tmp_path / "events.jsonl"
    p.write_text(
        '{"t": %d, "agent": "a", "kind": "note", "row": null}\n' % (10**400),
        encoding="utf-8",
    )

    assert len(events.read(p, since=0)) == 1
    assert events.read(p, since=10**401) == []


# --- appending: kinds, timestamps, serializability ------------------------


def test_kind_wrong_types_raise_valueerror_naming_allowed(tmp_path):
    """Every unusable kind -- None, numbers, bytes, containers, wrong case,
    padded, empty -- raises ValueError naming the allowed list, and writes
    nothing."""
    p = tmp_path / "events.jsonl"
    for bad in (None, 123, b"note", ["note"], "", "START", " note", "done"):
        with pytest.raises(ValueError) as exc:
            events.append(p, bad, "a", t=1)
        assert "start" in str(exc.value)
        assert not p.exists()


def test_append_t_wrong_types_rejected_without_touching_fs(tmp_path):
    """Bug found: string/bool/container timestamps were written verbatim,
    producing events that since-filtering then silently dropped and meter
    arithmetic would crash on. They now raise TypeError before any folder
    or file is created."""
    for i, bad in enumerate(("123", True, False, [1], {"t": 1}, b"1", object())):
        p = tmp_path / "sub" / ("e%d.jsonl" % i)
        with pytest.raises(TypeError):
            events.append(p, "note", "a", t=bad)
        assert not (tmp_path / "sub").exists()


def test_append_t_nonfinite_rejected_without_touching_fs(tmp_path):
    """Bug found: NaN/infinite t was written as the invalid-JSON tokens
    NaN/Infinity and then passed every since filter. It now raises
    ValueError and leaves the filesystem untouched."""
    for i, bad in enumerate((float("nan"), float("inf"), float("-inf"))):
        p = tmp_path / "sub" / ("e%d.jsonl" % i)
        with pytest.raises(ValueError):
            events.append(p, "note", "a", t=bad)
        assert not (tmp_path / "sub").exists()


def test_append_t_boundary_values_round_trip(tmp_path):
    """t=0 (falsy but valid), negative, large-float and big-int timestamps
    are stored exactly and filter inclusively."""
    p = tmp_path / "events.jsonl"
    for t in (0, -5, 1e308, 10**30):
        events.append(p, "note", "a", t=t)

    got = events.read(p)
    assert [e["t"] for e in got] == [0, -5, 1e308, 10**30]
    assert [e["t"] for e in events.read(p, since=10**30)] == [1e308, 10**30]


def test_unserializable_extra_rejected_without_touching_fs(tmp_path):
    """Bug found: an unserializable value raised TypeError only after the
    file had been opened, leaving an empty file (and created folders)
    behind. Serialization now happens first: nothing is created."""
    for i, extra in enumerate(
        ({"bad": object()}, {"bad": b"bytes"}, {"bad": {1, 2}})
    ):
        p = tmp_path / "sub" / ("e%d.jsonl" % i)
        with pytest.raises(TypeError):
            events.append(p, "note", "a", t=1, **extra)
        assert not (tmp_path / "sub").exists()


def test_circular_extra_rejected_without_touching_fs(tmp_path):
    """Bug found: a circular extra value raised ValueError after creating
    an empty log file. It now raises before the filesystem is touched."""
    loop = {}
    loop["self"] = loop
    p = tmp_path / "sub" / "events.jsonl"

    with pytest.raises(ValueError):
        events.append(p, "note", "a", t=1, loop=loop)
    assert not (tmp_path / "sub").exists()


def test_nonfinite_extra_rejected_without_touching_fs(tmp_path):
    """Bug found: NaN/Infinity in extra values was written as invalid JSON
    tokens that strict parsers reject. Such events now raise ValueError
    and create nothing."""
    for i, bad in enumerate((float("nan"), float("inf"))):
        p = tmp_path / "sub" / ("e%d.jsonl" % i)
        with pytest.raises(ValueError):
            events.append(p, "note", "a", t=1, score=bad)
        assert not (tmp_path / "sub").exists()


def test_lone_surrogate_rejected_without_touching_fs(tmp_path):
    """Bug found: a lone-surrogate string passed json.dumps (with
    ensure_ascii=False produces an unencodable str) and only failed at
    write time, after creating an empty file. It now raises ValueError
    before any file or folder exists."""
    p = tmp_path / "sub" / "a.jsonl"
    with pytest.raises(ValueError):
        events.append(p, "note", "\ud800", t=1)
    assert not (tmp_path / "sub").exists()

    p2 = tmp_path / "sub2" / "b.jsonl"
    with pytest.raises(ValueError):
        events.append(p2, "note", "a", t=1, **{"\ud800": "x"})
    assert not (tmp_path / "sub2").exists()


def test_huge_int_t_rejected_without_touching_fs(tmp_path):
    """Bug found: an int too large for JSON's digit limit raised ValueError
    after an empty file had been created. It now raises with the
    filesystem untouched."""
    p = tmp_path / "sub" / "events.jsonl"

    with pytest.raises(ValueError):
        events.append(p, "note", "a", t=10**5000)
    assert not (tmp_path / "sub").exists()


def test_non_string_agent_and_row_round_trip_when_serializable(tmp_path):
    """Pinned tolerance: JSON-serializable non-string agent/row values
    (including None and empty strings) round-trip verbatim, as downstream
    readers already handle them. Unserializable ones are covered above."""
    p = tmp_path / "events.jsonl"
    events.append(p, "note", "", row="", t=1)
    events.append(p, "note", 123, row=456, t=2)
    events.append(p, "note", None, row=["r1"], t=3)

    got = events.read(p)
    assert [(e["agent"], e["row"]) for e in got] == [
        ("", ""),
        (123, 456),
        (None, ["r1"]),
    ]


# --- unicode, long strings, escapes ---------------------------------------


def test_unicode_and_escapes_round_trip_on_one_line(tmp_path):
    """Unicode (CJK, emoji, RTL), embedded newline/tab/quotes/backslash and
    a NUL character in values survive a round trip, and the JSON encoding
    keeps the event on exactly one physical line."""
    p = tmp_path / "events.jsonl"
    agent = "a\nb\t\"q\" \\ ünïcodé 😀 \x00 end"
    events.append(p, "note", agent, row="行-🚀-مرحبا", t=1, note="snowman ☃")

    text = p.read_text(encoding="utf-8")
    assert text.count("\n") == 1
    got = events.read(p)
    assert got[0]["agent"] == agent
    assert got[0]["row"] == "行-🚀-مرحبا"
    assert got[0]["note"] == "snowman ☃"


def test_very_long_strings_round_trip(tmp_path):
    """100k-character agent/extra values append and read back intact and
    quickly (no truncation at any internal buffer boundary)."""
    p = tmp_path / "events.jsonl"
    long_agent = "a" * 100_000 + "é"
    long_note = "x" * 100_000

    events.append(p, "note", long_agent, t=1, note=long_note)

    got = events.read(p)
    assert got[0]["agent"] == long_agent
    assert got[0]["note"] == long_note


def test_append_creates_deep_parents_and_preserves_order(tmp_path):
    """Missing nested parent folders are created, and events read back in
    append order."""
    p = tmp_path / "a" / "b" / "c" / "events.jsonl"

    events.append(p, "start", "a", row="r1", t=1)
    events.append(p, "note", "a", row="r1", t=2)
    events.append(p, "end", "a", row="r1", t=3)

    assert [e["kind"] for e in events.read(p)] == ["start", "note", "end"]


# --- clock and injected I/O failures --------------------------------------


def test_default_timestamp_comes_from_time_time(tmp_path, monkeypatch):
    """With t omitted, the event timestamp is time.time() (faked here for a
    deterministic value)."""

    class FakeTime:
        def time(self):
            return 4242.5

    monkeypatch.setattr(events, "time", FakeTime())
    p = tmp_path / "events.jsonl"

    events.append(p, "note", "a")

    assert events.read(p)[0]["t"] == 4242.5


def test_time_failure_propagates_without_touching_fs(tmp_path, monkeypatch):
    """If the clock itself fails, append propagates the error and creates
    neither the parent folder nor the file."""

    class BoomTime:
        def time(self):
            raise RuntimeError("injected clock failure")

    monkeypatch.setattr(events, "time", BoomTime())
    p = tmp_path / "sub" / "events.jsonl"

    with pytest.raises(RuntimeError, match="injected clock failure"):
        events.append(p, "note", "a")
    assert not (tmp_path / "sub").exists()


def test_append_mkdir_failure_propagates(tmp_path, monkeypatch):
    """An injected folder-creation failure surfaces as OSError and no file
    appears."""

    def boom_mkdir(self, *args, **kwargs):
        raise PermissionError("injected mkdir failure")

    monkeypatch.setattr(Path, "mkdir", boom_mkdir)
    p = tmp_path / "sub" / "events.jsonl"

    with pytest.raises(OSError, match="injected mkdir failure"):
        events.append(p, "note", "a", t=1)
    assert not p.exists()


def test_append_open_failure_propagates(tmp_path, monkeypatch):
    """An injected open failure surfaces as OSError from append (the event
    was not recorded, so the caller must hear about it)."""

    def boom_open(*args, **kwargs):
        raise PermissionError("injected open failure")

    monkeypatch.setattr(events, "open", boom_open, raising=False)
    p = tmp_path / "events.jsonl"

    with pytest.raises(OSError, match="injected open failure"):
        events.append(p, "note", "a", t=1)
    assert not p.exists()


def test_append_write_failure_propagates(tmp_path, monkeypatch):
    """An injected write failure (e.g. full disk) surfaces as OSError."""

    class BoomHandle:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def write(self, data):
            raise OSError("injected write failure")

    monkeypatch.setattr(
        events, "open", lambda *a, **k: BoomHandle(), raising=False
    )
    p = tmp_path / "events.jsonl"

    with pytest.raises(OSError, match="injected write failure"):
        events.append(p, "note", "a", t=1)


def test_read_open_failure_returns_empty(tmp_path, monkeypatch):
    """An injected open failure on read is a tolerant [] (unreadable log),
    matching the missing-file behaviour."""

    def boom_open(*args, **kwargs):
        raise PermissionError("injected open failure")

    monkeypatch.setattr(events, "open", boom_open, raising=False)

    assert events.read(tmp_path / "events.jsonl") == []


def test_read_iteration_failure_returns_empty(tmp_path, monkeypatch):
    """An injected mid-read failure abandons the read as [] rather than
    raising or returning a half-parsed log."""
    p = tmp_path / "events.jsonl"
    p.write_text(
        '{"t": 1, "agent": "a", "kind": "note", "row": null}\n', encoding="utf-8"
    )

    class BoomHandle:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def __iter__(self):
            yield '{"t": 1, "agent": "a", "kind": "note", "row": null}\n'
            raise OSError("injected read failure")

        def readlines(self):
            raise OSError("injected read failure")

    monkeypatch.setattr(
        events, "open", lambda *a, **k: BoomHandle(), raising=False
    )

    assert events.read(p) == []
