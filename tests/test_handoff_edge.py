"""Edge-case tests for superleader.handoff.

These pin how build and parse behave on the messy input a real repository can
hand a lead agent: missing or blank fields, wrong types, unicode, very long
text, Windows paths, a UTF-8 BOM, and a hostile environment where I/O,
subprocess and network calls fail. Each test that caught a bug says so.
"""

import builtins
import socket
import subprocess
import urllib.request

import pytest

from superleader import handoff

LONG = ("word " * 11 + "`cmd`").strip()
KEYS = {"intent", "open_rows", "done_when", "files", "check"}


def _fields(**overrides):
    """Return valid build arguments with the given fields overridden."""
    values = {
        "intent": "intent " + LONG,
        "open_rows": "open " + LONG,
        "done_when": "done " + LONG,
        "files": "files " + LONG,
        "check": "check " + LONG,
    }
    values.update(overrides)
    return values


# --- empty and missing input -------------------------------------------------


@pytest.mark.parametrize("field", ["intent", "done_when", "files", "check"])
@pytest.mark.parametrize("bad", [None, "", "   ", "\n\t"])
def test_build_rejects_empty_required_fields(field, bad):
    """A required field of None, empty or whitespace-only text is missing."""
    with pytest.raises(ValueError) as exc:
        handoff.build(**_fields(**{field: bad}))
    assert field in str(exc.value)


@pytest.mark.parametrize("field", ["intent", "done_when", "files", "check"])
@pytest.mark.parametrize("bad", [[], [""], ["  ", "\t"]])
def test_build_rejects_list_of_blank_items(field, bad):
    """Bug found: a non-empty list of blank strings used to pass as content."""
    with pytest.raises(ValueError) as exc:
        handoff.build(**_fields(**{field: bad}))
    assert field in str(exc.value)


def test_build_allows_blank_open_rows_and_parses_them_as_empty():
    """OPEN is optional, so blank items render 'none' and parse back as []."""
    text = handoff.build(**_fields(open_rows=["", "  "]))
    assert "OPEN:\nnone" in text
    assert handoff.parse(text)["open_rows"] == []


@pytest.mark.parametrize("value", ["", "   ", "\n\n", None])
def test_parse_empty_input_returns_empty_fields(value):
    """Empty or missing text parses to a full record of empty fields."""
    parsed = handoff.parse(value)
    assert isinstance(parsed, dict)
    assert set(parsed) == KEYS
    for key in KEYS:
        assert parsed[key] == ""


# --- wrong types -------------------------------------------------------------


def test_build_renders_wrong_scalar_types_without_crashing():
    """Non-string scalar fields are rendered by their text, not rejected."""
    # The done_when carries a check verb: build refuses a done-when with no
    # checkable item (class 6), and a number on its own names none.
    text = handoff.build(123, 0, "3.5 passes", 7, 42)
    parsed = handoff.parse(text)
    assert parsed["intent"] == "123"
    assert parsed["open_rows"] == "0"
    assert parsed["done_when"] == "3.5 passes"
    assert parsed["files"] == "7"
    assert parsed["check"] == "42"


@pytest.mark.parametrize("value", [123, 3.5, ["INTENT: hello"], {"INTENT": "x"}])
def test_parse_coerces_non_string_types(value):
    """Bug found: parse used to raise AttributeError on int, float or list."""
    parsed = handoff.parse(value)
    assert set(parsed) == KEYS
    assert parsed["intent"] == ""
    assert parsed["check"] == ""


def test_parse_decodes_bytes():
    """Bug found: parse used to raise TypeError when handed encoded text."""
    text = handoff.build(**_fields(files=["superleader/handoff.py"]))
    parsed = handoff.parse(text.encode("utf-8"))
    assert parsed["intent"] == "intent " + LONG
    assert parsed["files"] == ["superleader/handoff.py"]


# --- unicode, BOM and very long text ----------------------------------------


def test_build_parse_unicode_and_very_long_strings():
    """Unicode titles and bodies survive, even when the brief is very long."""
    unicode_text = "café ☕ 标题 🚀 e\u0301"
    # The long body ends with a backtick command so the done-when it feeds
    # names a check (build refuses a done-when with no checkable item).
    long_text = ("word " * 1500 + "`cmd`").strip()
    files = ["superleader/handoff.py", unicode_text + ".py"]
    text = handoff.build(
        "intent " + unicode_text + " " + long_text,
        [unicode_text, long_text],
        [unicode_text, long_text],
        files,
        "python3 -m pytest -q",
        title=unicode_text,
    )
    parsed = handoff.parse(text)
    assert parsed["intent"] == "intent " + unicode_text + " " + long_text
    assert parsed["open_rows"] == [unicode_text, long_text]
    assert parsed["done_when"] == [unicode_text, long_text]
    assert parsed["files"] == files


def test_parse_ignores_leading_utf8_bom():
    """Bug found: a BOM used to hide the first INTENT heading from parse."""
    text = handoff.build(**_fields(files=["superleader/handoff.py"]))
    parsed = handoff.parse("\ufeff" + text)
    assert parsed["intent"] == "intent " + LONG
    assert parsed["files"] == ["superleader/handoff.py"]


# --- paths -------------------------------------------------------------------


def test_windows_style_paths_roundtrip():
    """Drive letters, spaces and UNC prefixes survive build then parse."""
    files = [
        r"C:\work\repo\a.py",
        r"D:\x y\b.py",
        r"\\server\share\f.py",
    ]
    check = r"C:\Python\python.exe -m pytest -q"
    text = handoff.build(**_fields(files=files, check=check))
    parsed = handoff.parse(text)
    assert parsed["files"] == files
    assert parsed["check"] == check


# --- text that spans lines ---------------------------------------------------


def test_list_item_with_newline_stays_one_item():
    """Bug found: a newline in an item broke the list on parse."""
    # "passes" keeps the done-when checkable: build refuses a done-when whose
    # items name nothing a command can verify (class 6).
    text = handoff.build(
        **_fields(open_rows=["first\nsecond", "third"],
                  done_when=["done\nnow passes"])
    )
    assert "- first second" in text
    parsed = handoff.parse(text)
    assert parsed["open_rows"] == ["first second", "third"]
    assert parsed["done_when"] == ["done now passes"]


def test_check_with_newline_is_collapsed_and_roundtrips():
    """Bug found: a second check line used to leak into FILES on parse."""
    text = handoff.build(
        **_fields(files=["a.py"], check="python3 -m pytest -q\necho done")
    )
    parsed = handoff.parse(text)
    assert parsed["check"] == "python3 -m pytest -q echo done"
    assert parsed["files"] == ["a.py"]


# --- environment failures ----------------------------------------------------


def test_build_and_parse_make_no_io_subprocess_or_network_call(monkeypatch):
    """The module works when every external call is rigged to fail."""

    def boom(*args, **kwargs):
        raise AssertionError("handoff must not make this external call")

    monkeypatch.setattr(builtins, "open", boom)
    monkeypatch.setattr(subprocess, "run", boom)
    monkeypatch.setattr(urllib.request, "urlopen", boom)
    monkeypatch.setattr(socket, "socket", boom)

    text = handoff.build(**_fields(files=["superleader/handoff.py"]))
    parsed = handoff.parse(text)
    assert parsed["intent"] == "intent " + LONG
    assert parsed["files"] == ["superleader/handoff.py"]


# --- other boundaries --------------------------------------------------------


def test_parse_accepts_markdown_headings_lowercase_labels_and_aliases():
    """Headings, lower-case labels and the alias keys all keep working."""
    text = (
        "## intent: do the thing\n"
        "## open: none\n"
        "## done when: run `x`\n"
        "## files: a.py\n"
        "CHECK: run\n"
    )
    parsed = handoff.parse(text)
    assert parsed["intent"] == "do the thing"
    assert parsed["open_rows"] == []
    assert parsed["done_when"] == "run `x`"
    assert parsed["files"] == "a.py"
    assert parsed["check"] == "run"
    assert parsed["open"] == parsed["open_rows"]
    assert parsed["done"] == parsed["done_when"]


def test_build_accepts_minimum_one_character_fields():
    """A single character is content; only truly blank fields are rejected."""
    # The done-when needs a check verb: build refuses a done-when with no
    # checkable item (class 6), so a bare "y" is no longer a finish line.
    text = handoff.build("x", None, "y passes", "z", "c")
    parsed = handoff.parse(text)
    assert parsed["intent"] == "x"
    assert parsed["open_rows"] == []
    assert parsed["done_when"] == "y passes"
    assert parsed["files"] == "z"
    assert parsed["check"] == "c"
