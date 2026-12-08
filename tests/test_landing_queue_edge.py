"""Edge-case tests for superleader.landing_queue.

Messy real input (empty/corrupt files, wrong types, unicode, Windows
paths, failing I/O) must never crash a lead agent using the queue.
Tests for bugs found while hardening say so in their docstring.
"""

import builtins
import os
from pathlib import Path

import pytest

from superleader import landing_queue


def test_missing_file_and_empty_queue_operations(tmp_path):
    """Missing file reads as an empty queue; empty-queue ops return None/False."""
    path = tmp_path / "missing.json"
    assert landing_queue.list(path) == []
    assert landing_queue.dequeue(path) is None
    assert landing_queue.peek(path) is None
    q = landing_queue.LandingQueue(path)
    assert len(q) == 0
    assert q.list() == []
    assert q.get(row="r1") is None
    assert q.contains(row="r1") is False
    assert q.dequeue() is None
    assert q.peek() is None


def test_no_path_is_an_in_memory_queue(tmp_path):
    """A queue with no path (or module calls with no path) never touches disk."""
    assert landing_queue.list() == []
    assert landing_queue.dequeue() is None
    q = landing_queue.LandingQueue()
    q.enqueue(row="r1", branch="b1")
    assert len(q) == 1
    assert q.dequeue()["row"] == "r1"
    assert q.dequeue() is None


def test_empty_whitespace_and_corrupt_files_read_as_empty(tmp_path):
    """Empty, whitespace-only, corrupt, and scalar-JSON files all read as []."""
    cases = {
        "empty.json": "",
        "ws.json": "  \n\t ",
        "corrupt.json": "{not json",
        "scalar.json": "42",
        "null.json": "null",
        "str.json": '"just a string"',
    }
    for name, content in cases.items():
        path = tmp_path / name
        path.write_text(content, encoding="utf-8")
        assert landing_queue.list(path) == [], name


def test_invalid_utf8_file_reads_as_empty_and_bom_is_tolerated(tmp_path):
    """Bug found: invalid UTF-8 bytes crashed list() with UnicodeDecodeError.

    A leading BOM (common from Windows editors) must also not hide items.
    """
    bad = tmp_path / "bad.json"
    bad.write_bytes(b"\xff\xfe\x00not utf-8 at all")
    assert landing_queue.list(bad) == []

    bom = tmp_path / "bom.json"
    bom.write_bytes(b'\xef\xbb\xbf[{"row": "bom1"}]')
    assert [i["row"] for i in landing_queue.list(bom)] == ["bom1"]


def test_unserializable_values_do_not_crash_or_truncate_queue(tmp_path):
    """Bug found: object()/bytes/circular/tuple-key/lone-surrogate values made
    enqueue raise TypeError/ValueError and truncated the queue file mid-write,
    losing previously queued rows. Saving must simply not persist them.
    """
    path = tmp_path / "q.json"
    landing_queue.enqueue(path, row="good")

    circular = {}
    circular["self"] = circular
    bad_calls = [
        lambda: landing_queue.enqueue(path, row=object()),
        lambda: landing_queue.enqueue(path, row=b"bytes-value"),
        lambda: landing_queue.enqueue(path, row="c", extra=circular),
        lambda: landing_queue.enqueue(path, {("a", "b"): 1, "row": "t"}),
        lambda: landing_queue.enqueue(path, row="\ud800lone-surrogate"),
    ]
    for call in bad_calls:
        item = call()  # must not raise
        assert item is not None
        assert [i["row"] for i in landing_queue.list(path)] == ["good"]

    # The queue is still usable afterwards.
    landing_queue.enqueue(path, row="good2")
    assert [i["row"] for i in landing_queue.list(path)] == ["good", "good2"]


def test_bytes_path_round_trips(tmp_path):
    """Bug found: a bytes path was stringified into a junk file named b'...'."""
    path = tmp_path / "q.json"
    landing_queue.enqueue(os.fsencode(path), row="rb")
    assert [i["row"] for i in landing_queue.list(path)] == ["rb"]


def test_wrong_type_paths_become_in_memory_queues(tmp_path, monkeypatch):
    """Bug found: int/list/dict-without-path-key paths were stringified into
    junk files (``12345``, ``['a']``, ``r1``) in the working directory.
    They must become in-memory queues (path None) and create nothing.
    """
    monkeypatch.chdir(tmp_path)

    class BadPathLike:
        def __fspath__(self):
            return 123  # os.fspath rejects non-str/bytes results

    for bad_path in (12345, ["a", "b"], {"row": "r1"}, BadPathLike(), 3.5, True):
        q = landing_queue.LandingQueue(bad_path)
        assert q.path is None, bad_path
        q.enqueue(row="in-memory")
        assert len(q) == 1
    assert landing_queue.list(path=12345) == []
    assert list(tmp_path.iterdir()) == []


def test_null_byte_path_does_not_crash(tmp_path):
    """Bug found: a path containing a null byte crashed enqueue with
    ``ValueError: embedded null byte`` instead of acting in-memory."""
    item = landing_queue.enqueue("a\x00b.json", row="rn")
    assert item["row"] == "rn"
    assert landing_queue.LandingQueue("a\x00b.json").path is None
    assert landing_queue.list("a\x00b.json") == []


def test_windows_style_paths_round_trip(tmp_path, monkeypatch):
    """Windows drive and relative paths must round-trip, not crash or depend
    on the host treating backslash as a literal filename character."""
    monkeypatch.chdir(tmp_path)
    landing_queue.enqueue(r"C:\Users\dev\q.json", row="drive")
    assert [i["row"] for i in landing_queue.list(r"C:\Users\dev\q.json")] == ["drive"]
    if os.name != "nt":
        assert (tmp_path / "C:" / "Users" / "dev" / "q.json").exists()

    landing_queue.enqueue(r"sub\dir\q.json", row="relative")
    assert [i["row"] for i in landing_queue.list(r"sub\dir\q.json")] == ["relative"]


def test_unicode_and_very_long_values_round_trip(tmp_path):
    """Unicode titles/branches/filenames and very long strings survive a
    save+reload unchanged."""
    path = tmp_path / "café-queue.json"
    long_row = "r" * 100_000
    landing_queue.enqueue(path, row="café-日本-😀", branch="feat/café-😀")
    landing_queue.enqueue(path, row=long_row)
    items = landing_queue.list(path)
    assert items[0]["row"] == "café-日本-😀"
    assert items[0]["branch"] == "feat/café-😀"
    assert items[1]["row"] == long_row
    assert len(items[1]["row"]) == 100_000


def test_wrong_type_items_and_positionals_do_not_crash(tmp_path):
    """List/scalar/None enqueues are accepted without crashing the queue."""
    path = tmp_path / "q.json"
    landing_queue.enqueue(path, ["rL", "bL", "wL"])
    landing_queue.enqueue(path, 123)
    landing_queue.enqueue(path, None)
    items = landing_queue.list(path)
    assert len(items) == 3
    assert items[0]["row"] == "rL"
    assert items[0]["branch"] == "bL"
    assert items[1]["row"] == 123
    assert items[2]["status"] == "queued"


def test_empty_string_and_zero_rows_round_trip(tmp_path):
    """Boundary row values ``""`` and ``0`` are stored, not dropped or defaulted."""
    path = tmp_path / "q.json"
    landing_queue.enqueue(path, row="")
    landing_queue.enqueue(path, row=0)
    assert [i["row"] for i in landing_queue.list(path)] == ["", 0]
    q = landing_queue.LandingQueue(path)
    assert q.get(row="")["row"] == ""


def test_positional_row_selector_selects_matching_item(tmp_path):
    """Bug found: string selectors on a bound queue were mistaken for paths
    and ignored, so get/dequeue returned the first item and dequeue("missing")
    silently removed the first item."""
    path = tmp_path / "q.json"
    q = landing_queue.LandingQueue(path)
    q.enqueue(row="r1", branch="b1")
    q.enqueue(row="r2", branch="b2")

    assert q.get("r2")["row"] == "r2"
    assert q.dequeue("missing") is None
    assert [i["row"] for i in q.list()] == ["r1", "r2"]
    assert q.dequeue("r2")["row"] == "r2"
    assert [i["row"] for i in q.list()] == ["r1"]


def test_list_limit_offset_boundaries(tmp_path):
    """Bug found: limit=True acted as limit=1 and limit=-1/offset=-1 sliced
    from the end. Only non-negative non-bool ints may page."""
    path = tmp_path / "q.json"
    q = landing_queue.LandingQueue(path)
    for row in ("a", "b", "c"):
        q.enqueue(row=row)

    assert q.list(limit=0) == []
    assert [i["row"] for i in q.list(limit=2)] == ["a", "b"]
    assert [i["row"] for i in q.list(limit=10**9)] == ["a", "b", "c"]
    assert [i["row"] for i in q.list(offset=2)] == ["c"]
    assert q.list(offset=10**9) == []
    assert [i["row"] for i in q.list(limit=True)] == ["a", "b", "c"]
    assert [i["row"] for i in q.list(limit=-1)] == ["a", "b", "c"]
    assert [i["row"] for i in q.list(offset=-1)] == ["a", "b", "c"]
    assert [i["row"] for i in q.list(limit="2")] == ["a", "b", "c"]
    assert [i["row"] for i in q.list(offset=None)] == ["a", "b", "c"]


def test_getitem_slicing_and_boundaries(tmp_path):
    """Bug found: q[0:1] crashed with ValueError from dict(list_slice).
    Slices return lists of copies; bad indices raise standard errors."""
    path = tmp_path / "q.json"
    q = landing_queue.LandingQueue(path)
    q.enqueue(row="a")
    q.enqueue(row="b")
    q.enqueue(row="c")

    assert q[0]["row"] == "a"
    assert q[-1]["row"] == "c"
    assert [i["row"] for i in q[0:2]] == ["a", "b"]
    assert [i["row"] for i in q[::-1]] == ["c", "b", "a"]
    with pytest.raises(IndexError):
        q[3]
    with pytest.raises(TypeError):
        q["row"]


def test_dequeue_index_and_insert_boundaries(tmp_path):
    """Out-of-range indices are safe: dequeue returns None and changes
    nothing; insert clamps to the ends instead of crashing."""
    path = tmp_path / "q.json"
    landing_queue.enqueue(path, row="a")
    landing_queue.enqueue(path, row="b")
    q = landing_queue.LandingQueue(path)

    assert q.dequeue(index=999) is None
    assert q.dequeue(index=-999) is None
    assert [i["row"] for i in q.list()] == ["a", "b"]
    assert q.dequeue(index=-1)["row"] == "b"
    assert q.dequeue(index=0)["row"] == "a"
    assert q.dequeue(index=0) is None

    q.insert(999, row="last")
    q.insert(-999, row="first")
    q.insert(0, row="also-first")
    assert [i["row"] for i in q.list()] == ["also-first", "first", "last"]


def test_update_status_without_status_is_no_op(tmp_path):
    """Bug found: update_status() wrote status=None into the first item and
    positional (row, status) arguments were ignored. No status means no-op;
    a given status updates both status aliases and persists."""
    path = tmp_path / "q.json"
    q = landing_queue.LandingQueue(path)
    q.enqueue(row="r1")
    q.enqueue(row="r2")

    assert q.update_status() is None
    assert [i["status"] for i in q.list()] == ["queued", "queued"]

    updated = q.update_status("r2", "done")
    assert updated["status"] == "done"
    assert updated["state"] == "done"
    assert [i["status"] for i in q.list()] == ["queued", "done"]

    updated = q.update_status(status="landed", row="r1")
    assert updated["status"] == "landed"
    assert [i["status"] for i in landing_queue.list(path)] == ["landed", "done"]

    assert q.update_status("missing", "done") is None


def test_caller_dict_is_not_mutated(tmp_path):
    """Bug found: module enqueue popped ``path`` out of the caller's dict."""
    path = tmp_path / "q.json"
    item_dict = {"path": str(path), "row": "rm", "branch": "bm"}
    snapshot = dict(item_dict)
    item = landing_queue.enqueue(item_dict)
    assert item["row"] == "rm"
    assert item_dict == snapshot
    assert [i["row"] for i in landing_queue.list(path)] == ["rm"]


def test_read_failure_is_treated_as_empty(tmp_path, monkeypatch):
    """Injected read failure (OSError) must not crash a lead agent."""
    path = tmp_path / "q.json"
    path.write_text('[{"row": "r1"}]', encoding="utf-8")

    def boom(self, *args, **kwargs):
        raise OSError("injected read failure")

    monkeypatch.setattr(Path, "read_text", boom)
    assert landing_queue.list(path) == []
    assert len(landing_queue.LandingQueue(path)) == 0


def test_write_failure_does_not_crash_enqueue(tmp_path, monkeypatch):
    """Injected write failure (OSError from open) leaves enqueue usable
    in-memory instead of raising."""
    path = tmp_path / "q.json"
    real_open = builtins.open

    def fake_open(file, *args, **kwargs):
        if str(file).endswith("q.json"):
            raise OSError("injected write failure")
        return real_open(file, *args, **kwargs)

    monkeypatch.setattr(builtins, "open", fake_open)
    q = landing_queue.LandingQueue(path)
    item = q.enqueue(row="r1")
    assert item["row"] == "r1"
    assert len(q) == 1
    assert q.list()[0]["row"] == "r1"


def test_mkdir_failure_does_not_crash_enqueue(tmp_path, monkeypatch):
    """Injected failure creating the queue's parent directory is tolerated."""
    path = tmp_path / "a" / "b" / "q.json"

    def boom(self, *args, **kwargs):
        raise OSError("injected mkdir failure")

    monkeypatch.setattr(Path, "mkdir", boom)
    item = landing_queue.enqueue(path, row="r1")
    assert item["row"] == "r1"
    assert landing_queue.list(path) == []


def test_directory_as_queue_path_does_not_crash(tmp_path):
    """A directory where the queue file should be reads as empty and
    enqueue returns its item instead of raising IsADirectoryError."""
    directory = tmp_path / "dirq"
    directory.mkdir()
    assert landing_queue.list(directory) == []
    item = landing_queue.enqueue(directory, row="rd")
    assert item["row"] == "rd"
    assert landing_queue.list(directory) == []
