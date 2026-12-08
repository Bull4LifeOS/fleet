"""Edge-case tests for superleader.brief with empty, wrong-typed and messy input.

These pin how the module treats input a lead agent might actually feed
it from a user's repository: missing or binary file content, unicode
titles, Windows paths, CRLF briefs, BOMs, and very long strings.  Tests
whose docstring says "Bug found" failed against the module before the
smallest fix that accompanies them; the rest pin pre-existing behaviour
so a refactor cannot silently change it.  Everything here is in-process
and tiny -- no subprocess, network, sleeping or huge inputs -- so the
suite always finishes quickly.
"""

from pathlib import Path

import pytest

from superleader import brief

GOOD = {
    "title": "Title",
    "intent": "intent text that is long enough",
    "open_rows": ["open one"],
    "done": ["done one", "done two"],
    "files": "files.py",
    "check": "pytest -q",
}

EMPTY_PARSE = {
    "title": "",
    "intent": "",
    "open_rows": "",
    "done": [],
    "files": "",
    "check": "",
    "if_time": None,
}


def _build(**overrides):
    """Build a brief from GOOD fields with the given overrides applied."""
    fields = dict(GOOD)
    fields.update(overrides)
    return brief.build(
        fields["title"],
        fields["intent"],
        fields["open_rows"],
        fields["done"],
        fields["files"],
        fields["check"],
        if_time=fields.get("if_time"),
    )


class _BadStr:
    """An object whose __str__ raises, standing in for a hostile field value."""

    def __str__(self):
        raise RuntimeError("boom")


def test_parse_empty_and_missing_input_defaults():
    """Pin: None, empty and whitespace-only input parse to empty fields."""
    for text in (None, "", "   ", "\n\n", "\r\n\t"):
        assert brief.parse(text) == EMPTY_PARSE


def test_parse_wrong_types_do_not_crash():
    """Bug found: parse(123) / parse(list) / parse(bytes) used to raise
    AttributeError/TypeError; non-text input now coerces like brief_lint
    does (None -> "", bytes decoded, anything else via str), and an
    object whose __str__ raises is treated as empty."""
    for text in (123, 3.14, ["# Title"], {"a": 1}, Path("some/brief.md"), _BadStr()):
        assert brief.parse(text) == EMPTY_PARSE


def test_parse_bytes_and_bytearray_decode():
    """Bug found: parse(b"...") raised TypeError on str startswith checks;
    bytes are now decoded UTF-8/replace, so a brief read in binary mode
    (even with invalid bytes) still parses."""
    raw = b"# Title\nINTENT: intent \xff here\nDONE WHEN:\n- done one\nFILES: f.py\nCHECK: pytest -q"
    parsed = brief.parse(raw)
    assert parsed["title"] == "Title"
    assert parsed["intent"].startswith("intent ")
    assert parsed["intent"].endswith(" here")
    assert parsed["done"] == ["done one"]
    assert parsed["files"] == "f.py"
    assert parsed["check"] == "pytest -q"
    assert brief.parse(bytearray(raw))["done"] == ["done one"]


def test_build_missing_parts_wrong_types_and_empty_containers():
    """Bug found: b"" and [None] counted as content and rendered as
    "b''" / "- None"; every content-free form of a required part now
    raises ValueError naming that part."""
    cases = [
        ("intent", None), ("intent", ""), ("intent", b""), ("intent", []),
        ("intent", [None, ""]), ("intent", _BadStr()),
        ("done", None), ("done", []), ("done", [None]), ("done", ["", "  "]),
        ("done", b""),
        ("files", None), ("files", ""), ("files", [None]), ("files", b""),
        ("check", None), ("check", ""), ("check", ["", " "]), ("check", b""),
    ]
    for field, bad in cases:
        with pytest.raises(ValueError) as exc:
            _build(**{field: bad})
        assert field in str(exc.value).lower()


def test_build_falsy_but_present_boundary_values():
    """Pin: 0 and False are content, not missing -- emptiness is checked
    on the rendered text, not on truthiness."""
    text = _build(intent=0, done=[0], check=0, if_time=0)
    assert "INTENT: 0" in text
    assert "\n- 0\n" in text
    assert "CHECK: 0" in text
    assert "IF TIME: 0" in text
    assert "INTENT: False" in _build(intent=False)


def test_build_bytes_fields_decode_not_repr():
    """Bug found: bytes fields rendered as "b'...'" reprs; they are now
    decoded, so a brief built from binary-mode values round-trips."""
    text = _build(
        title=b"Title",
        intent=b"intent text",
        open_rows=[b"open one"],
        done=[b"done one"],
        files=b"files.py",
        check=b"pytest -q",
        if_time=b"later",
    )
    assert "b'" not in text
    parsed = brief.parse(text)
    assert parsed["title"] == "Title"
    assert parsed["intent"] == "intent text"
    assert parsed["open_rows"] == ["open one"]
    assert parsed["done"] == ["done one"]
    assert parsed["files"] == "files.py"
    assert parsed["check"] == "pytest -q"
    assert parsed["if_time"] == "later"


def test_build_check_list_and_tuple_not_repr():
    """Bug found: CHECK was rendered with str(check), so a list/tuple
    check became "['pytest -q']"; it now uses the scalar rendering."""
    text = _build(check=["pytest -q", "lint"])
    assert "['pytest" not in text
    assert brief.parse(text)["check"] == "pytest -q, lint"
    assert brief.parse(_build(check=("pytest -q",)))["check"] == "pytest -q"


def test_build_list_items_none_and_empty_skipped():
    """Bug found: None/empty list items rendered as "- None"/"- " lines
    that parse could not read back; content-free items are skipped."""
    text = _build(
        open_rows=[None, "open one", ""],
        done=["", "done one", None, b"done two"],
        files=[None, "f.py"],
    )
    assert "- None" not in text
    parsed = brief.parse(text)
    assert parsed["open_rows"] == ["open one"]
    assert parsed["done"] == ["done one", "done two"]
    assert parsed["files"] == ["f.py"]


def test_multiline_title_check_if_time_and_items_folded():
    """Bug found: a newline in the one-line title/CHECK/IF TIME slots or
    in a list item was read back as a new part, a spoofed IF TIME, or
    lost text; those values are now folded onto a single line."""
    text = _build(
        title="My\nTitle",
        done=["first done\n- injected item", "second done"],
        check="pytest -q\nIF TIME: spoofed",
        if_time="do extra\nlater",
    )
    parsed = brief.parse(text)
    assert parsed["title"] == "My Title"
    assert parsed["intent"] == GOOD["intent"]
    assert parsed["done"] == ["first done - injected item", "second done"]
    assert parsed["check"] == "pytest -q IF TIME: spoofed"
    assert parsed["if_time"] == "do extra later"


def test_if_time_empty_variants_emit_no_line():
    """Bug found: if_time=[] or [""] passed the old str() guard and
    emitted an empty "IF TIME: " line; empty variants emit no line."""
    for empty in (None, "", "   ", [], [""], [None], b""):
        text = _build(if_time=empty)
        assert "IF TIME" not in text
        assert brief.parse(text)["if_time"] is None


def test_unicode_and_very_long_round_trip():
    """Pin: unicode (accents, combining marks, emoji) and long strings
    survive a build/parse round-trip unchanged (multi-line intent body
    scalars keep their internal spacing)."""
    intent = "intent café e\u0301 \U0001f680" * 200
    done = ["done {} {}".format(i, "é" * 10) for i in range(250)]
    text = _build(
        title="Título \U0001f680" + "x" * 1000,
        intent=intent,
        done=done,
        files="fïle.py",
        check="pytest -q \U0001f680",
    )
    parsed = brief.parse(text)
    assert parsed["title"] == "Título \U0001f680" + "x" * 1000
    assert parsed["intent"] == intent.strip()
    assert parsed["done"] == done
    assert parsed["files"] == "fïle.py"
    assert parsed["check"] == "pytest -q \U0001f680"


def test_windows_paths_and_crlf():
    """Pin: Windows paths keep their backslashes as a scalar and as list
    items, and a CRLF brief (as written by a Windows editor) parses."""
    scalar = brief.parse(_build(files=r"C:\work\repo\superleader\brief.py"))
    assert scalar["files"] == r"C:\work\repo\superleader\brief.py"
    listed = brief.parse(_build(files=[r"C:\work\a.py", r"D:\work\b.py"]))
    assert listed["files"] == [r"C:\work\a.py", r"D:\work\b.py"]
    crlf = (
        "# Title\r\nINTENT: intent text here\r\nOPEN ROWS: open\r\n"
        "DONE WHEN:\r\n- done one\r\n- done two\r\n"
        "FILES: C:\\work\\f.py\r\nCHECK: pytest -q\r\n"
    )
    parsed = brief.parse(crlf)
    assert parsed["title"] == "Title"
    assert parsed["done"] == ["done one", "done two"]
    assert parsed["files"] == r"C:\work\f.py"
    assert parsed["check"] == "pytest -q"


def test_parse_bom_prefixed_text():
    """Bug found: a UTF-8 BOM before the title or the first label made
    that line invisible to the parser (title lost, INTENT dropped)."""
    parsed = brief.parse(
        "\ufeff# Title\nINTENT: intent text\nFILES: f.py\nCHECK: pytest -q"
    )
    assert parsed["title"] == "Title"
    assert parsed["intent"] == "intent text"
    parsed = brief.parse("\ufeffINTENT: intent text\nFILES: f.py\nCHECK: pytest -q")
    assert parsed["intent"] == "intent text"


def test_parse_star_and_empty_bullets():
    """Bug found: handwritten '* ' bullets and empty '-' bullets made
    parse collapse a whole body into one string; they now parse as
    items, matching what brief_lint counts as checkable."""
    text = (
        "# Title\n"
        "INTENT: intent text\n"
        "OPEN ROWS:\n* open one\n* open two\n"
        "DONE WHEN:\n* done one\n* done two\n"
        "FILES:\n* a.py\n* b.py\n"
        "CHECK: pytest -q\n"
    )
    parsed = brief.parse(text)
    assert parsed["open_rows"] == ["open one", "open two"]
    assert parsed["done"] == ["done one", "done two"]
    assert parsed["files"] == ["a.py", "b.py"]
    sparse = brief.parse("INTENT: i\nDONE WHEN:\n- \n- done two\nFILES: f\nCHECK: c")
    assert sparse["done"] == ["", "done two"]


def test_build_parse_no_io_subprocess_or_network(monkeypatch):
    """Pin: brief makes no I/O, subprocess or network calls at all, so
    injecting a failure into each of those entry points (faked to raise
    immediately, never waited on) cannot crash or hang build/parse."""
    import socket
    import subprocess
    import urllib.request

    def boom(*args, **kwargs):
        raise AssertionError("brief must not do I/O")

    monkeypatch.setattr(socket, "socket", boom)
    monkeypatch.setattr(socket, "create_connection", boom)
    monkeypatch.setattr(subprocess, "Popen", boom)
    monkeypatch.setattr(subprocess, "run", boom)
    monkeypatch.setattr(urllib.request, "urlopen", boom)

    parsed = brief.parse(_build(if_time="extra"))
    assert parsed["done"] == GOOD["done"]
    assert parsed["check"] == GOOD["check"]
    assert parsed["if_time"] == "extra"


def test_build_optional_parts_empty_and_scalar_done():
    """Pin: empty open_rows renders as 'none' and parses back to [],
    a missing title emits no heading, and a scalar done parses to a
    one-item list."""
    for empty in (None, "", [], ["", None]):
        text = _build(open_rows=empty)
        # A scalar empty renders "OPEN ROWS: none", a list empty renders
        # the heading then "none" on its own line; both parse back to [].
        assert "OPEN ROWS: none" in text or "OPEN ROWS:\nnone" in text
        assert brief.parse(text)["open_rows"] == []
    for no_title in (None, "", "   "):
        text = _build(title=no_title)
        assert text.startswith("INTENT:")
        assert brief.parse(text)["title"] == ""
    assert brief.parse(_build(done="done single"))["done"] == ["done single"]


def test_parse_handwritten_lowercase_out_of_order_no_colons():
    """Pin: handwritten briefs with lowercase labels, parts out of
    order, a missing colon, and a colon-less CHECK line still parse."""
    text = (
        "files: f.py\n"
        "check pytest -q\n"
        "intent: intent text here\n"
        "done when\n"
        "- done one\n"
        "- done two\n"
    )
    parsed = brief.parse(text)
    assert parsed["intent"] == "intent text here"
    assert parsed["done"] == ["done one", "done two"]
    assert parsed["files"] == "f.py"
    assert parsed["check"] == "pytest -q"
    assert parsed["if_time"] is None
