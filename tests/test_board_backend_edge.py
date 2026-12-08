"""Edge-case tests for ``superleader.board_backend``.

Why this file exists: ``BoardBackend`` is the shared contract every board
backend builds on, and new users will hand it messy real input -- empty or
missing arguments, wrong types, unicode titles, Windows-style paths, boundary
ids. These tests pin how the base class treats that input (fail loudly with
``NotImplementedError``, pass subclass input through verbatim, and never touch
the filesystem or the network), so a lead agent running the kit on a user's
repository gets a clear error instead of a hang or a cryptic crash.

Nothing here opens a file, starts a subprocess, or uses the network: the only
backend used is the in-memory recording subclass below, and the one real
backend-adjacent class touched is ``BoardError`` itself. Every test is a pure
in-memory call, so the whole file runs in milliseconds.
"""

import copy
import pickle
import socket
import subprocess
import urllib.request

import pytest

from superleader import board, board_backend
from superleader.board_backend import BoardBackend

# A long unicode string: accented, CJK, emoji and combining marks, repeated
# so length edge cases (truncation, encoding) would show up if any existed.
LONG_UNICODE = "café-日本語-🎉-é-" * 1000


class RecordingBackend(BoardBackend):
    """In-memory backend that records every call verbatim and returns canned rows.

    Why: the base class alone only raises, so to prove what a subclass would
    receive from messy input we need the smallest possible concrete backend.
    It stores arguments untouched (no coercion, no copying) and performs no
    I/O, which also makes any accidental I/O in the base class observable.
    """

    def __init__(self, path=None, *args, **kwargs):
        """Store the path verbatim and delegate the rest to the base class."""
        super().__init__(path, *args, **kwargs)
        self.path = path
        self.calls = []

    def rows(self, assignee=None, status=None):
        """Record the filters and return an empty list."""
        self.calls.append(("rows", assignee, status))
        return []

    def row(self, id=None):
        """Record the id and return a row echoing it."""
        self.calls.append(("row", id))
        return {"id": id}

    def claim(self, id=None):
        """Record the id and return a claimed row echoing it."""
        self.calls.append(("claim", id))
        return {"id": id, "status": "claimed"}

    def note(self, id=None, text=None):
        """Record the id and text and return a row echoing both."""
        self.calls.append(("note", id, text))
        return {"id": id, "note": text}

    def create(self, *args, **kwargs):
        """Record the payload and return a minimal created marker."""
        self.calls.append(("create", args, kwargs))
        return {"created": True}


def _boom(*args, **kwargs):
    """Stand-in for an I/O entry point that must never be called here."""
    raise AssertionError("board_backend must not perform I/O")


def test_missing_and_empty_input_still_raises_named_not_implemented():
    """Empty/missing calls on the base fail loudly, naming the missing method."""
    base = BoardBackend()
    cases = [
        ("rows", lambda: base.rows()),
        ("row", lambda: base.row()),
        ("row", lambda: base.row(None)),
        ("row", lambda: base.row("")),
        ("claim", lambda: base.claim()),
        ("claim", lambda: base.claim(None)),
        ("note", lambda: base.note()),
        ("note", lambda: base.note(None, None)),
        ("note", lambda: base.note(1, "")),
        ("create", lambda: base.create()),
        ("create", lambda: base.create(None)),
    ]
    for name, call in cases:
        with pytest.raises(NotImplementedError) as excinfo:
            call()
        assert name in str(excinfo.value)


def test_wrong_typed_values_raise_not_implemented_and_are_not_mutated():
    """Wrong-typed ids, texts and filters give NotImplementedError, never a crash.

    The base ignores its arguments, so mutable wrong-typed values (lists,
    dicts) must come back from the call untouched rather than coerced,
    copied-into, or choked on.
    """
    base = BoardBackend()
    sentinel_list = ["not", "an", "id"]
    sentinel_dict = {"id": [1, 2, 3]}
    wrong_values = [None, 0, -1, 1.5, True, b"7", sentinel_list, sentinel_dict,
                    object(), float("inf")]
    for value in wrong_values:
        with pytest.raises(NotImplementedError):
            base.row(value)
        with pytest.raises(NotImplementedError):
            base.claim(value)
        with pytest.raises(NotImplementedError):
            base.note(value, value)
        with pytest.raises(NotImplementedError):
            base.rows(assignee=value, status=value)
    assert sentinel_list == ["not", "an", "id"]
    assert sentinel_dict == {"id": [1, 2, 3]}


def test_unexpected_keyword_names_are_rejected_with_type_error():
    """Wrong keyword *names* (as opposed to wrong-typed values) stay a TypeError.

    ``rows`` takes only assignee/status and ``row``/``claim``/``note`` take
    ``id`` (and ``text``): a caller using another backend's spelling such as
    ``row_id=`` or guessing ``limit=`` gets Python's standard loud TypeError
    instead of a silently ignored argument.
    """
    base = BoardBackend()
    with pytest.raises(TypeError):
        base.rows(limit=1)
    with pytest.raises(TypeError):
        base.row(row_id=1)
    with pytest.raises(TypeError):
        base.note(1, "text", by="someone")


def test_constructor_with_missing_none_and_wrong_typed_args_does_no_io(tmp_path, monkeypatch):
    """Construction accepts any junk arguments and touches no file (no I/O).

    The base ``__init__`` is documented to accept and ignore arguments so
    subclasses can define their own; pin that it never opens a path, whatever
    type the caller passed, by exploding ``open`` for the duration.
    """
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("builtins.open", _boom)
    for args, kwargs in [
        ((), {}),
        ((None,), {}),
        ((None, None), {}),
        ((), {"path": None, "agent": None}),
        ((123, [], {}, b"C:\\board.db", object()), {}),
        ((), {"anything": object()}),
    ]:
        instance = BoardBackend(*args, **kwargs)
        assert isinstance(instance, BoardBackend)
    assert list(tmp_path.iterdir()) == []


def test_windows_and_unicode_paths_are_accepted_verbatim_without_files(tmp_path, monkeypatch):
    """Windows-style and unicode path strings are stored verbatim, never opened.

    Backends receive path-like constructor arguments from user config on any
    platform; on this base they must pass through a subclass unchanged and
    create nothing on disk, even strings that are paths on another OS.
    """
    monkeypatch.chdir(tmp_path)
    paths = [
        r"C:\boards\demo\board.db",
        r"\\server\share\board.db",
        "C:/boards/café-🎉/board.db",
        r"~\board.db",
        LONG_UNICODE,
        "",
    ]
    for path in paths:
        bare = BoardBackend(path, agent="é")
        assert isinstance(bare, BoardBackend)
        recording = RecordingBackend(path)
        assert recording.path is path
        assert recording.rows() == []
    assert list(tmp_path.iterdir()) == []


def test_recording_subclass_receives_boundary_and_wrong_typed_ids_verbatim():
    """Boundary/wrong-typed ids and texts reach a subclass exactly as passed.

    Pins that the contract layer does not coerce ``id``/``text`` (no str(),
    no int(), no truthiness collapse): ``0``, ``-1``, huge ints, bytes,
    ``None``, empty strings and unhashable values arrive identical, because
    each concrete backend formats ids its own way.
    """
    recording = RecordingBackend()
    ids = [None, "", 0, -1, 2 ** 63, 10 ** 30, True, 1.5, b"7", [], {},
           LONG_UNICODE, float("inf")]
    for value in ids:
        assert recording.row(value) == {"id": value}
        assert recording.calls[-1][1] is value
        recording.claim(value)
        assert recording.calls[-1][1] is value
    texts = [None, "", 0, b"bytes", ["note"], {"note": 1}, LONG_UNICODE]
    for text in texts:
        recording.note("row-1", text)
        assert recording.calls[-1] == ("note", "row-1", text)
        assert recording.calls[-1][2] is text


def test_rows_filters_keep_empty_and_falsy_values_distinct_from_missing():
    """``rows(assignee="", status=0)`` is not the same call as ``rows()``.

    Empty-string and other falsy filters are real filter values a user may
    pass; the contract defaults them to ``None`` only when omitted, and a
    subclass must be able to tell the two apart.
    """
    recording = RecordingBackend()
    recording.rows()
    assert recording.calls[-1] == ("rows", None, None)
    recording.rows(assignee="", status=0)
    assert recording.calls[-1] == ("rows", "", 0)
    assert recording.calls[-1][1] is not None
    recording.rows(assignee=False, status="")
    assert recording.calls[-1][1] is False
    assert recording.calls[-1][2] == ""


def test_partial_subclass_unimplemented_methods_still_raise_by_name():
    """A subclass implementing only some calls fails loudly on the rest.

    Pins the documented purpose of the base: a half-finished backend raises
    ``NotImplementedError`` naming the method, rather than silently
    returning ``None`` for the calls it forgot.
    """
    class OnlyRows(BoardBackend):
        def rows(self, assignee=None, status=None):
            return [{"id": 1, "assignee": assignee, "status": status}]

    partial = OnlyRows()
    assert partial.rows(assignee="é") == [
        {"id": 1, "assignee": "é", "status": None}
    ]
    calls = [
        ("row", lambda: partial.row(1)),
        ("claim", lambda: partial.claim(1)),
        ("note", lambda: partial.note(1, "text")),
        ("create", lambda: partial.create(title="t")),
    ]
    for name, call in calls:
        with pytest.raises(NotImplementedError) as excinfo:
            call()
        assert name in str(excinfo.value)


def test_cooperative_mixin_after_backend_receives_constructor_args():
    """Bug found: args were dropped for a mixin placed after BoardBackend.

    ``BoardBackend.__init__`` swallowed ``*args``/``**kwargs`` and called
    ``super().__init__()`` with nothing, so in ``class Combo(BoardBackend,
    Mixin)`` the mixin's required arguments never arrived: they were lost
    silently, or the mixin crashed with a confusing missing-argument error.
    The base must forward its arguments to the next ``__init__`` in the MRO
    when there is one (and keep ignoring them when the next is ``object``).
    A mixin placed *before* the backend already worked and must keep working.
    """
    class LabelMixin:
        def __init__(self, label="default", *, tag=None):
            self.label = label
            self.tag = tag
            super().__init__()

    class BackendFirst(BoardBackend, LabelMixin):
        pass

    class MixinFirst(LabelMixin, BoardBackend):
        pass

    combo = BackendFirst("hello", tag="t")
    assert combo.label == "hello"
    assert combo.tag == "t"

    combo = MixinFirst("world", tag="u")
    assert combo.label == "world"
    assert combo.tag == "u"


def test_plain_subclass_super_init_with_any_args_still_works():
    """A plain subclass calling ``super().__init__(junk)`` keeps working.

    Guards the cooperative fix above: with no mixin after the base, the next
    ``__init__`` is ``object``'s, which accepts no arguments -- forwarding
    there would crash every ordinary subclass that passes a path through.
    """
    class StoresPath(BoardBackend):
        def __init__(self, path=None, *args, **kwargs):
            super().__init__(path, *args, **kwargs)
            self.path = path

    for value in [None, "", 0, [], {}, b"C:\\board.db", LONG_UNICODE, object()]:
        stored = StoresPath(value, agent="é", extra=object())
        assert stored.path is value


def test_injected_io_failure_is_never_touched_by_base(monkeypatch):
    """Injected I/O failures cannot surface: the base performs no I/O at all.

    Fakes every plausible I/O entry point (``open``, ``urlopen``, subprocess,
    raw sockets) with a failing stand-in, then constructs the base with a
    path-like argument and calls its methods. The only acceptable outcome is
    the usual ``NotImplementedError`` -- proof construction and calls neither
    open files nor reach for the network, so they cannot hang on a dead
    server or a missing disk.
    """
    monkeypatch.setattr("builtins.open", _boom)
    monkeypatch.setattr(urllib.request, "urlopen", _boom)
    monkeypatch.setattr(subprocess, "run", _boom)
    monkeypatch.setattr(subprocess, "Popen", _boom)
    monkeypatch.setattr(socket, "create_connection", _boom)
    monkeypatch.setattr(socket, "getaddrinfo", _boom)

    base = BoardBackend(r"C:\nope\board.db", agent="é")
    recording = RecordingBackend(r"C:\nope\board.db")
    assert recording.rows() == []
    for call in (base.rows, base.row, base.claim, base.note, base.create):
        with pytest.raises(NotImplementedError):
            call()


def test_subclass_failure_propagates_once_unchanged_without_retry():
    """A subclass's I/O failure reaches the caller unchanged, exactly once.

    The base defines the contract only; it must not swallow, wrap or retry a
    backend's own failure (retrying a dead disk/server is how a lead agent
    ends up waiting minutes). Pins: same exception instance, one call.
    """
    sentinel = OSError("stored board vanished")
    calls = []

    class FailingBackend(BoardBackend):
        def rows(self, assignee=None, status=None):
            calls.append("rows")
            raise sentinel

        def row(self, id=None):
            calls.append("row")
            raise BoardBackend.BoardError(404, "missing café 🎉")

    failing = FailingBackend()
    with pytest.raises(OSError) as excinfo:
        failing.rows()
    assert excinfo.value is sentinel
    assert calls == ["rows"]

    with pytest.raises(board_backend.BoardError) as excinfo:
        failing.row(999999)
    assert excinfo.value.status == 404
    assert excinfo.value.message == "missing café 🎉"
    assert calls == ["rows", "row"]


def test_create_passes_through_unicode_long_and_wrong_typed_payloads():
    """``create`` payloads (unicode titles, wrong types, empty) pass verbatim."""
    recording = RecordingBackend()
    recording.create()
    assert recording.calls[-1] == ("create", (), {})
    recording.create(title=LONG_UNICODE, assignee="é🎉", score="not-a-number",
                     extra=[], nested={"k": [1, 2]})
    _, args, kwargs = recording.calls[-1]
    assert args == ()
    assert kwargs["title"] is LONG_UNICODE
    assert kwargs["assignee"] == "é🎉"
    assert kwargs["score"] == "not-a-number"
    assert kwargs["extra"] == []
    recording.create({"title": LONG_UNICODE}, ["positional", None])
    _, args, kwargs = recording.calls[-1]
    assert args[0] == {"title": LONG_UNICODE}
    assert args[1] == ["positional", None]
    assert recording.create(title="x") == {"created": True}


def test_board_error_and_aliases_are_the_same_objects():
    """Re-exported ``BoardError`` and the short aliases are identical objects.

    Backends and tests raise/catch ``BoardError`` through whichever name they
    imported; if an alias drifted to a different class, ``except BoardError``
    in caller code would silently miss backend errors.
    """
    assert board_backend.BoardError is board.BoardError
    assert BoardBackend.BoardError is board.BoardError
    assert board_backend.BoardBase is BoardBackend
    assert board_backend.BaseBoard is BoardBackend
    assert board_backend.Backend is BoardBackend

    class ViaAlias(board_backend.Backend):
        def rows(self, assignee=None, status=None):
            return []

    assert isinstance(ViaAlias(), BoardBackend)

    err = BoardBackend.BoardError(404, "missing café 🎉")
    assert err.status == 404
    assert err.message == "missing café 🎉"
    assert str(err) == "missing café 🎉"
    long_err = BoardBackend.BoardError(0, LONG_UNICODE)
    assert long_err.message is LONG_UNICODE
    assert BoardBackend.BoardError(None, "").status is None


def test_bare_instances_are_independent_and_copyable():
    """Bare instances carry no shared state and survive copy/pickle.

    The base stores nothing on the instance, so two instances (or a copy)
    must not see each other's attributes -- shared mutable class state here
    would leak one user's board configuration into another's.
    """
    one = BoardBackend()
    two = BoardBackend("ignored", agent="é")
    copied = copy.copy(one)
    assert copied is not one
    copied.marker = 1
    assert not hasattr(one, "marker")
    assert not hasattr(two, "marker")

    restored = pickle.loads(pickle.dumps(two))
    assert type(restored) is BoardBackend
    with pytest.raises(NotImplementedError):
        restored.rows()
