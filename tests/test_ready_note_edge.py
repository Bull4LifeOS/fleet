"""Edge-case tests for superleader.ready_note with messy real-world input.

The module makes no I/O, subprocess or network calls of its own, so injected
failures are faked with hostile objects: a value whose ``__str__`` raises, a
dict whose ``get`` raises, and an iterable that raises mid-scan (as a failed
board read would). No real network or filesystem failure is involved.
"""

import pytest

from superleader import ready_note


class BrokenStr:
    """An object whose string conversion always fails."""

    def __str__(self):
        raise RuntimeError("broken __str__")


class ExplodingDict(dict):
    """A dict whose lookup always fails."""

    def get(self, key, default=None):
        raise RuntimeError("simulated failed lookup")


class ExplodingIterable:
    """Yields a few items, then raises instead of finishing the scan."""

    def __init__(self, items, explode_after):
        self._items = items
        self._explode_after = explode_after

    def __iter__(self):
        for index, item in enumerate(self._items):
            if index == self._explode_after:
                raise RuntimeError("simulated failed board read")
            yield item


def test_ready_branch_whitespace_cannot_inject_note_tokens():
    """Bug found: a branch with spaces/newlines was emitted verbatim, so the
    note became multi-token or multi-line and ``parse`` read a fake branch/sha.
    """
    note = ready_note.ready("main\nLANDED evil", "abcdef1")
    assert "\n" not in note and "\r" not in note
    parsed = ready_note.parse(note)
    assert parsed["kind"] == "READY"
    assert parsed["branch"] == "main_LANDED_evil"
    assert parsed["sha"] == "abcdef1"
    assert ready_note.ready("my branch", "abcdef1") == "READY my_branch abcdef1"
    assert ready_note.ready("a\tb", "abcdef1") == "READY a_b abcdef1"
    assert ready_note.ready("  main  ", "abcdef1") == "READY main abcdef1"


def test_ready_branch_windows_path_unicode_and_bytes():
    """Bug found: a bytes branch was rendered as ``b'main'``; Windows-style
    backslashes and unicode branch names must instead survive a round trip.
    """
    wind = ready_note.ready(r"feat\win-branch", "abcdef1")
    assert wind == r"READY feat\win-branch abcdef1"
    assert ready_note.parse(wind)["branch"] == r"feat\win-branch"
    assert ready_note.ready("mäin", "abcdef1") == "READY mäin abcdef1"
    assert ready_note.ready(b"main", "abcdef1") == "READY main abcdef1"


def test_ready_broken_branch_object_does_not_raise():
    """Bug found: ``ready`` crashed when the branch's ``__str__`` raised,
    because the branch was formatted with ``%s`` unguarded.
    """
    note = ready_note.ready(BrokenStr(), "abcdef1")
    assert note == "READY None abcdef1"
    assert "\n" not in note


def test_seen_broken_str_and_bytes_do_not_crash():
    """Bug found: ``seen`` crashed on an object whose ``__str__`` raises and
    rendered bytes evidence as ``b'...'`` instead of decoding it.
    """
    assert ready_note.seen(BrokenStr()) == "SEEN: "
    assert ready_note.seen(b"caf\xc3\xa9") == "SEEN: café"
    assert ready_note.seen(b"\xff\xfe") == "SEEN: \ufffd\ufffd"
    assert ready_note.seen(bytearray(b"hello")) == "SEEN: hello"


def test_seen_all_line_breaks_collapse_to_one_line():
    """Bug found: only CR/LF were normalised, so VT, FF, NEL, LS, PS and the
    file/group/record separators stayed in the output and broke the
    documented one-line promise of ``seen``.
    """
    out = ready_note.seen("a\vb\fc\x85d\u2028e\u2029f\x1cg")
    assert out == "SEEN: a; b; c; d; e; f; g"
    for ch in ("\n", "\r", "\v", "\f", "\x85", "\u2028", "\u2029", "\x1c"):
        assert ch not in out


def test_seen_controls_and_surrogates_are_text_safe():
    """Bug found: NUL/DEL control characters were kept verbatim and a lone
    surrogate made the output impossible to encode as UTF-8 later.
    """
    out = ready_note.seen("a\x00b\x7fc\ud800d")
    assert out == "SEEN: a?b?c?d"
    assert out.encode("utf-8")  # must not raise
    assert ready_note.seen("a\tb") == "SEEN: a\tb"  # tabs stay readable
    assert ready_note.ready("a\ud800b", "abcdef1") == "READY a?b abcdef1"


def test_seen_windows_path_long_unicode_and_boundary():
    """Pin: Windows paths keep their backslashes; exactly 300 chars is kept,
    301+ is cut to 297 plus ``...`` even for astral-plane characters.
    """
    assert ready_note.seen(r"dir\sub\notes.txt") == r"SEEN: dir\sub\notes.txt"
    assert ready_note.seen("x" * 300) == "SEEN: " + "x" * 300
    out = ready_note.seen("😀" * 10000)
    assert out.endswith("...")
    assert len(out) == len("SEEN: ") + 297 + 3
    assert out.encode("utf-8")


def test_parse_bytes_bom_and_crlf_windows_input():
    """Bug found: a bytes note was stringified to ``b'READY ...'`` and missed,
    and a UTF-8 BOM (as written by Windows editors) hid the READY token.
    """
    r = ready_note.parse(b"READY main abcdef1")
    assert r["kind"] == "READY" and r["branch"] == "main" and r["sha"] == "abcdef1"
    assert r["text"] == "READY main abcdef1"
    r = ready_note.parse(b"\xef\xbb\xbfREADY main abcdef1")
    assert r["kind"] == "READY" and r["branch"] == "main"
    r = ready_note.parse("\ufeffREADY main abcdef1")
    assert r["kind"] == "READY" and r["sha"] == "abcdef1"
    r = ready_note.parse("READY main abcdef1\r\n")
    assert r["kind"] == "READY" and r["branch"] == "main" and r["sha"] == "abcdef1"
    r = ready_note.parse(b"SEEN: caf\xff")
    assert r["kind"] == "SEEN" and r["text"] == "SEEN: caf\ufffd"


def test_parse_colon_ready_and_landed_forms():
    """Bug found: ``SEEN:`` and ``FIX:`` spellings were recognised but the
    analogous ``READY:`` / ``LANDED:`` spellings were not.
    """
    r = ready_note.parse("READY: main abcdef1")
    assert r["kind"] == "READY" and r["branch"] == "main" and r["sha"] == "abcdef1"
    r = ready_note.parse("LANDED: feat deadbeef")
    assert r["kind"] == "LANDED" and r["branch"] == "feat" and r["sha"] == "deadbeef"
    found = ready_note.latest_ready([{"note": "READY: new 2222222"}])
    assert found["branch"] == "new"


def test_parse_broken_str_and_surrogate_do_not_raise():
    """Bug found: ``parse`` crashed on an object whose ``__str__`` raises and
    kept lone surrogates that later explode when encoded.
    """
    r = ready_note.parse(BrokenStr())
    assert r == {"kind": None, "branch": None, "sha": None, "text": ""}
    r = ready_note.parse("\ud800READY main abcdef1")
    assert r["kind"] is None
    assert r["text"] == "?READY main abcdef1"
    assert r["text"].encode("utf-8")


def test_parse_windows_path_branch_and_very_long_note():
    """Pin: backslashes in a branch token survive parsing, and a very long
    note parses without truncation or error.
    """
    r = ready_note.parse(r"READY feat\win-branch abcdef1")
    assert r["branch"] == r"feat\win-branch" and r["sha"] == "abcdef1"
    long_note = "random " + "x" * 50000
    r = ready_note.parse(long_note)
    assert r["kind"] is None and r["text"] == long_note
    r = ready_note.parse("READY " + "b" * 5000 + " " + "a" * 5000)
    assert r["kind"] == "READY" and len(r["branch"]) == 5000 and len(r["sha"]) == 5000


def test_latest_ready_survives_failing_iterable_and_items():
    """Bug found: a board iterable raising mid-scan, a dict whose ``get``
    raises, or a broken-string item crashed ``latest_ready`` (or lost the
    READY notes already seen) instead of degrading gracefully.
    """
    notes = [{"note": "READY old 1111111"}, {"note": "READY new 2222222"}]
    found = ready_note.latest_ready(ExplodingIterable(notes, explode_after=1))
    assert found is not None and found["branch"] == "old"
    assert ready_note.latest_ready(ExplodingIterable(notes, explode_after=0)) is None
    messy = [BrokenStr(), ExplodingDict(), {"note": "READY new 2222222"}]
    found = ready_note.latest_ready(messy)
    assert found is not None and found["branch"] == "new" and found["sha"] == "2222222"
    assert ready_note.latest_ready([BrokenStr(), ExplodingDict()]) is None


def test_latest_ready_single_note_and_bad_containers():
    """Bug found: a single note passed instead of a list was scanned
    character-by-character (string/bytes) or key-by-key (dict) and missed.
    """
    assert ready_note.latest_ready("READY a 1111111")["branch"] == "a"
    assert ready_note.latest_ready({"note": "READY b 2222222"})["branch"] == "b"
    assert ready_note.latest_ready(b"READY c 3333333")["branch"] == "c"
    assert ready_note.latest_ready(42) is None
    assert ready_note.latest_ready(0) is None


def test_ready_sha_boundaries_stay_strict():
    """Pin: seven hex chars is the minimum, longer shas are cut to twelve,
    and internal whitespace or non-ASCII digits are rejected.
    """
    assert ready_note.ready("main", "ABCDEF1") == "READY main ABCDEF1"
    assert ready_note.ready("main", "a" * 10000) == "READY main " + "a" * 12
    for bad in ("abcdef", "abc def1234", "abc\ndef1234", "１２３４５６７"):
        with pytest.raises(ValueError):
            ready_note.ready("main", bad)
