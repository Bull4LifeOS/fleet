import os
from pathlib import Path
from types import SimpleNamespace

import pytest

from superleader import brief_lint, precompact


def test_write_creates_file_with_all_parts(tmp_path):
    path = tmp_path / "handoff.md"
    result = precompact.write(
        path,
        rows=["t_1 build the writer", "t_2 check the writer"],
        claims=["agent-a took t_1"],
        decisions=["land only checked work"],
        next_step="wake and read this file first",
    )
    assert result == path
    text = path.read_text(encoding="utf-8")
    assert "t_1 build the writer" in text
    assert "t_2 check the writer" in text
    assert "agent-a took t_1" in text
    assert "land only checked work" in text
    assert "wake and read this file first" in text
    assert "CLAIMS:" in text
    assert "DECISIONS:" in text
    assert "NEXT STEP:" in text
    assert brief_lint.lint(text) == []


def test_write_creates_parent_directories(tmp_path):
    path = tmp_path / "nested" / "deep" / "handoff.md"
    precompact.write(path, ["row one is still open here"], [], [], "next step text")
    assert path.is_file()


def test_write_accepts_a_string_path(tmp_path):
    path = tmp_path / "handoff.md"
    precompact.write(str(path), ["row one is still open here"], [], [], "next step text")
    assert "row one is still open here" in path.read_text(encoding="utf-8")


def test_write_twice_keeps_one_file_with_newest_content(tmp_path):
    path = tmp_path / "handoff.md"
    precompact.write(
        path, ["old row should disappear"], ["old claim"], ["old decision"], "old next step"
    )
    precompact.write(
        path,
        ["new row replaces the old one"],
        ["new claim"],
        ["new decision"],
        "new next step",
    )
    assert [p.name for p in tmp_path.iterdir()] == ["handoff.md"]
    text = path.read_text(encoding="utf-8")
    assert "new row replaces the old one" in text
    assert "new next step" in text
    assert "old row should disappear" not in text
    assert "old next step" not in text
    assert brief_lint.lint(text) == []


def test_empty_inputs_still_pass_brief_lint(tmp_path):
    path = tmp_path / "handoff.md"
    precompact.write(path, [], [], [], "")
    text = path.read_text(encoding="utf-8")
    assert "no open rows were recorded" in text
    assert brief_lint.lint(text) == []


def test_none_inputs_still_pass_brief_lint(tmp_path):
    path = tmp_path / "handoff.md"
    precompact.write(path, None, None, None, None)
    text = path.read_text(encoding="utf-8")
    assert brief_lint.lint(text) == []


def test_dict_rows_and_mappings_are_rendered(tmp_path):
    path = tmp_path / "handoff.md"
    precompact.write(
        path,
        rows=[{"id": "t_9", "title": "build the writer", "status": "open"}],
        claims={"t_9": "agent-a"},
        decisions={"t_9": "ship when the check is green"},
        next_step="run the check",
    )
    text = path.read_text(encoding="utf-8")
    assert "t_9 build the writer" in text
    assert "status: open" in text
    assert "t_9: agent-a" in text
    assert "ship when the check is green" in text
    assert brief_lint.lint(text) == []


def test_single_strings_are_one_item_not_characters(tmp_path):
    path = tmp_path / "handoff.md"
    precompact.write(path, "one open row", "one claim", "one decision", "one next step")
    text = path.read_text(encoding="utf-8")
    assert "- one open row" in text
    assert "- one claim" in text
    assert "- one decision" in text
    assert "NEXT STEP: one next step" in text
    assert brief_lint.lint(text) == []


def test_multiline_items_are_flattened_and_still_lint_clean(tmp_path):
    path = tmp_path / "handoff.md"
    precompact.write(
        path,
        ["> a quoted line\nINTENT: not a real section"],
        [],
        [],
        "first line\nsecond line",
    )
    text = path.read_text(encoding="utf-8")
    assert "first line second line" in text
    assert brief_lint.lint(text) == []


def test_very_short_inputs_still_pass_brief_lint(tmp_path):
    path = tmp_path / "handoff.md"
    precompact.write(path, ["r1"], ["c1"], ["d1"], "n1")
    text = path.read_text(encoding="utf-8")
    assert "r1" in text
    assert brief_lint.lint(text) == []


def test_render_returns_lint_clean_text_without_writing():
    text = precompact.render(
        ["row one is still open here"], ["a claim is recorded here"], [], "take row one next"
    )
    assert brief_lint.lint(text) == []
    assert "take row one next" in text


def test_large_inputs_still_pass_brief_lint(tmp_path):
    path = tmp_path / "handoff.md"
    rows = ["row %d %s" % (i, "word " * 40) for i in range(100)]
    precompact.write(path, rows, ["claim " * 100] * 20, [], "next " * 200)
    text = path.read_text(encoding="utf-8")
    assert len(text) <= 6000
    assert brief_lint.lint(text) == []


def test_write_without_path_raises_valueerror():
    with pytest.raises(ValueError):
        precompact.write("", ["row one is still open here"], [], [], "next step")


def test_record_objects_and_generators_are_rendered(tmp_path):
    path = tmp_path / "handoff.md"
    rows = (row for row in [SimpleNamespace(id="t_5", title="object row", status="open")])
    precompact.write(path, rows, [], [], "next step text")
    text = path.read_text(encoding="utf-8")
    assert "t_5 object row" in text
    assert "status: open" in text
    assert brief_lint.lint(text) == []


def test_written_path_is_named_in_the_file(tmp_path):
    path = tmp_path / "handoff.md"
    precompact.write(path, ["row one is still open here"], [], [], "next step text")
    assert str(path) in path.read_text(encoding="utf-8")
    assert Path(path).is_file()


def test_many_tiny_items_are_trimmed_to_fit_the_lint(tmp_path):
    """Bug found: bullet/newline overhead alone could push a handoff past 6000."""
    path = tmp_path / "handoff.md"
    precompact.write(path, ["r%d" % i for i in range(3000)], [], [], "next step text")
    text = path.read_text(encoding="utf-8")
    assert len(text) <= 6000
    assert "r0" in text
    assert brief_lint.lint(text) == []


def test_odd_values_and_lone_surrogates_do_not_crash_the_writer(tmp_path):
    """A bad row must not stop the handoff being written before the context cuts."""

    class BadText:
        def __str__(self):
            raise RuntimeError("no text here")

    path = tmp_path / "handoff.md"
    precompact.write(
        path,
        [None, b"bytes row", BadText(), "good \ud800 row"],
        [],
        [],
        b"bytes next",
    )
    text = path.read_text(encoding="utf-8")
    assert "bytes row" in text
    assert "good ? row" in text
    assert "bytes next" in text
    assert brief_lint.lint(text) == []


def test_write_accepts_bytes_path(tmp_path):
    path = tmp_path / "handoff.md"
    precompact.write(
        os.fsencode(str(path)), ["row one is still open here"], [], [], "next step text"
    )
    assert path.is_file()


@pytest.mark.parametrize("bad_path", [None, "", "   ", 123, object()])
def test_write_rejects_an_unnamed_or_non_path_path(bad_path):
    with pytest.raises(ValueError):
        precompact.write(bad_path, ["row one is still open here"], [], [], "next step")
