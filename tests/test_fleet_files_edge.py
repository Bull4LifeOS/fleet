"""Edge-case tests for superleader.fleet_files.

These pin how the fleet markdown/HTML writer behaves on the messy input
a lead agent gets from a real repository: empty or missing reports and
destinations, wrong types, unicode and very long strings, Windows-style
paths, and injected I/O failures. Tests that found a bug say so in their
docstring; the fix landed in ``superleader/fleet_files.py`` together
with the test. Everything here is fast, local and network-free.
"""

import os
import sys
from pathlib import Path

import pytest

from superleader import fleet_files


def test_empty_and_missing_input_raises_without_writing(tmp_path, monkeypatch):
    """Missing/empty destination is a ValueError, never a write into cwd.

    Bug found: ``fleet_files.write(report, "")`` used to treat the empty
    string as ``Path("") == "."`` and silently write ``fleet.md`` and
    ``fleet.html`` into the current working directory.
    """
    monkeypatch.chdir(tmp_path)
    with pytest.raises(ValueError):
        fleet_files.write()
    with pytest.raises(ValueError):
        fleet_files.write({"a": 1})
    with pytest.raises(ValueError):
        fleet_files.write({"a": 1}, directory=None)
    with pytest.raises(ValueError):
        fleet_files.write({"a": 1}, "")
    with pytest.raises(ValueError):
        fleet_files.write({"a": 1}, directory=b"")
    # Nothing at all was created in the (would-be) current directory.
    assert list(tmp_path.iterdir()) == []


def test_none_and_empty_report_still_write_both_files(tmp_path):
    """None, empty dict and empty list reports render the empty sections."""
    for index, report in enumerate((None, {}, [])):
        out = tmp_path / ("out%d" % index)
        md_path, html_path = fleet_files.write(report, out)
        assert md_path.exists() and html_path.exists()
        assert "Fleet report" in md_path.read_text(encoding="utf-8")


def test_wrong_type_directory_raises_type_error_without_writing(tmp_path, monkeypatch):
    """Non-path destinations (int, float, bool, list, dict) are TypeErrors."""
    monkeypatch.chdir(tmp_path)
    for bad in (123, 1.5, True, ["x"], {"x": 1}, object()):
        with pytest.raises(TypeError):
            fleet_files.write({"a": 1}, bad)
    with pytest.raises(TypeError):
        fleet_files.write({"a": 1}, directory=123)
    # No fleet files leaked into the current directory.
    assert not (tmp_path / "fleet.md").exists()
    assert not (tmp_path / "fleet.html").exists()


def test_bytes_directory_is_decoded(tmp_path):
    """Bytes destinations work; they are advertised as dirlike.

    Bug found: ``_is_dirlike`` accepts ``bytes`` but ``Path(bytes)``
    raises ``TypeError``, so ``write(report, b"/tmp/out")`` always
    crashed despite bytes being an accepted-looking input.
    """
    out = os.fsencode(str(tmp_path / "bytes-out"))
    md_path, html_path = fleet_files.write({"a": 1}, out)
    assert Path(md_path).exists() and Path(html_path).exists()
    assert md_path.name == "fleet.md" and html_path.name == "fleet.html"

    out2 = bytearray(os.fsencode(str(tmp_path / "bytearray-out")))
    md_path2, _html_path2 = fleet_files.write({"a": 1}, directory=out2)
    assert Path(md_path2).exists()


def test_unicode_report_text_round_trips(tmp_path):
    """Unicode titles (accents, CJK, emoji) survive into both files."""
    report = {
        "rows": [
            {
                "id": "r1",
                "title": "héllo 世界 🌍",
                "assignee": "agent-λ",
            }
        ]
    }
    md_path, html_path = fleet_files.write(report, tmp_path / "out")
    assert "héllo 世界 🌍" in md_path.read_text(encoding="utf-8")
    assert "héllo 世界 🌍" in html_path.read_text(encoding="utf-8")


def test_lone_surrogates_do_not_crash_the_write(tmp_path):
    """Lone surrogates in text are replaced with '?' instead of crashing.

    Bug found: text containing a lone surrogate (e.g. from JSON
    ``"\\ud800"``) made the UTF-8 write raise ``UnicodeEncodeError``,
    whether the surrogate came from an override or from a rendered
    report title.
    """
    report = {
        "rows": [
            {"id": "r1", "title": "bad \ud800 title", "assignee": "a"}
        ]
    }
    md_path, html_path = fleet_files.write(report, tmp_path / "out")
    # Files are valid UTF-8 when read back strictly.
    assert "bad" in md_path.read_text(encoding="utf-8")
    assert html_path.read_text(encoding="utf-8")

    md_path2, _ = fleet_files.write(
        {"a": 1},
        tmp_path / "out2",
        markdown="override \ud800 héllo 🌍",
        html="<p>ok</p>",
    )
    text = md_path2.read_text(encoding="utf-8")
    assert "héllo 🌍" in text
    assert "\ud800" not in text


def test_very_long_and_empty_overrides_are_exact_boundaries(tmp_path):
    """Long overrides are written verbatim; empty override means empty file."""
    long_md = "y" * 50000
    md_path, html_path = fleet_files.write(
        {"a": 1}, tmp_path / "out", markdown=long_md, html=""
    )
    assert md_path.read_text(encoding="utf-8") == long_md
    assert html_path.read_bytes() == b""

    # A very long unicode title in the report also just works.
    report = {
        "rows": [
            {"id": "r2", "title": "é" * 5000, "assignee": "agent"}
        ]
    }
    md_path2, _ = fleet_files.write(report, tmp_path / "out2")
    assert "é" * 100 in md_path2.read_text(encoding="utf-8")


def test_windows_style_drive_path_uses_separators(tmp_path, monkeypatch):
    """A ``C:\\...`` string destination is treated as nested separators.

    Bug found: on POSIX the raw string ``r"C:\\fleet\\out"`` was used
    as one literal filename containing backslashes, unlike
    ``Path(PureWindowsPath(...))`` which already splits it.
    """
    if os.name == "nt":
        pytest.skip("a windows drive path is absolute on windows")
    monkeypatch.chdir(tmp_path)
    md_path, html_path = fleet_files.write({"a": 1}, r"C:\fleet\out")
    assert Path(md_path).exists() and Path(html_path).exists()
    parts = Path(md_path).parts
    assert parts[-3:] == ("fleet", "out", "fleet.md")
    assert all("\\" not in part for part in parts)


def test_bad_directory_values_raise_clean_errors(tmp_path):
    """Null bytes, over-long components and surrogate paths fail cleanly."""
    with pytest.raises(ValueError):
        fleet_files.write({"a": 1}, "bad\x00dir")
    with pytest.raises(OSError):
        fleet_files.write({"a": 1}, tmp_path / ("x" * 300))
    # A lone surrogate cannot be encoded by the filesystem; the error
    # (UnicodeEncodeError, a ValueError) is clean either way.
    with pytest.raises((ValueError, OSError)):
        fleet_files.write({"a": 1}, tmp_path / "bad\ud800")


def test_directory_that_is_an_existing_file_raises_oserror(tmp_path):
    """Pointing the writer at a regular file raises OSError, file intact."""
    target = tmp_path / "afile"
    target.write_text("keep me", encoding="utf-8")
    with pytest.raises(OSError):
        fleet_files.write({"a": 1}, target)
    assert target.read_text(encoding="utf-8") == "keep me"


def test_injected_replace_failure_keeps_old_files_and_no_temp_litter(
    tmp_path, monkeypatch
):
    """A failing os.replace leaves previous files and no temp files behind."""
    out = tmp_path / "out"
    out.mkdir()
    (out / "fleet.md").write_text("old md", encoding="utf-8")
    (out / "fleet.html").write_text("old html", encoding="utf-8")

    def failing_replace(src, dst):
        raise OSError("injected disk failure")

    monkeypatch.setattr(os, "replace", failing_replace)
    with pytest.raises(OSError):
        fleet_files.write({"a": 1}, out)
    assert (out / "fleet.md").read_text(encoding="utf-8") == "old md"
    assert (out / "fleet.html").read_text(encoding="utf-8") == "old html"
    assert {p.name for p in out.iterdir()} == {"fleet.md", "fleet.html"}


def test_injected_second_write_failure_leaves_both_old_files(tmp_path, monkeypatch):
    """Failing to write the second file must not publish the first.

    Bug found: files were written one at a time, so a failure while
    writing ``fleet.html`` left a brand-new ``fleet.md`` next to the
    stale ``fleet.html``. Both files are now staged before either
    destination is replaced.
    """
    out = tmp_path / "out"
    out.mkdir()
    (out / "fleet.md").write_text("old md", encoding="utf-8")
    (out / "fleet.html").write_text("old html", encoding="utf-8")

    real_fdopen = os.fdopen
    calls = {"n": 0}

    def flaky_fdopen(*args, **kwargs):
        calls["n"] += 1
        if calls["n"] == 2:
            raise OSError("injected failure on second file")
        return real_fdopen(*args, **kwargs)

    monkeypatch.setattr(os, "fdopen", flaky_fdopen)
    with pytest.raises(OSError):
        fleet_files.write({"a": 1}, out)
    assert (out / "fleet.md").read_text(encoding="utf-8") == "old md"
    assert (out / "fleet.html").read_text(encoding="utf-8") == "old html"
    assert {p.name for p in out.iterdir()} == {"fleet.md", "fleet.html"}


def test_injected_fsync_failure_still_writes(tmp_path, monkeypatch):
    """fsync is best-effort: its failure does not fail the write."""

    def failing_fsync(fd):
        raise OSError("injected fsync failure")

    monkeypatch.setattr(os, "fsync", failing_fsync)
    md_path, html_path = fleet_files.write({"a": 1}, tmp_path / "out")
    assert md_path.exists() and html_path.exists()
    assert "Fleet report" in md_path.read_text(encoding="utf-8")


def test_raising_renderer_falls_back_to_plain_output(tmp_path, monkeypatch):
    """A renderer that always raises falls back to the simple rendering."""

    class RaisingRenderer:
        def render_markdown(self, report):
            raise RuntimeError("renderer boom")

        def render_html(self, report):
            raise RuntimeError("renderer boom")

    monkeypatch.setattr(fleet_files, "fleet_markdown", RaisingRenderer())
    monkeypatch.setattr(fleet_files, "fleet_html", RaisingRenderer())
    md_path, html_path = fleet_files.write({"a": 1}, tmp_path / "out")
    assert md_path.read_text(encoding="utf-8").startswith("# Fleet report")
    assert '{"a": 1}' in md_path.read_text(encoding="utf-8")
    assert "<html" in html_path.read_text(encoding="utf-8")


def test_evil_renderer_result_and_module_do_not_crash(tmp_path, monkeypatch):
    """Renderer results/modules raising from attribute access are tolerated.

    Bug found: an object whose ``text`` property (or module whose
    ``__getattr__``) raised ``RuntimeError`` crashed the whole write,
    because only ``AttributeError`` was being defended against.
    """

    class EvilResult:
        def __getattr__(self, name):
            raise RuntimeError("attribute boom")

        def __str__(self):
            return "from-str"

    class EvilResultRenderer:
        def render_markdown(self, report):
            return EvilResult()

        def render_html(self, report):
            return EvilResult()

    monkeypatch.setattr(fleet_files, "fleet_markdown", EvilResultRenderer())
    monkeypatch.setattr(fleet_files, "fleet_html", EvilResultRenderer())
    md_path, _html_path = fleet_files.write({"a": 1}, tmp_path / "out")
    assert md_path.read_text(encoding="utf-8") == "from-str"

    class EvilModule:
        def __getattr__(self, name):
            raise RuntimeError("module boom")

    monkeypatch.setattr(fleet_files, "fleet_markdown", EvilModule())
    monkeypatch.setattr(fleet_files, "fleet_html", EvilModule())
    md_path2, html_path2 = fleet_files.write({"a": 1}, tmp_path / "out2")
    assert md_path2.read_text(encoding="utf-8").startswith("# Fleet report")
    assert html_path2.exists()


def test_invalid_utf8_bytes_override_is_replaced_not_fatal(tmp_path):
    """Invalid UTF-8 in a bytes override becomes U+FFFD, not an exception.

    Bug found: ``b"\\xff"`` overrides raised ``UnicodeDecodeError``
    from the strict ``.decode("utf-8")`` in the override handling.
    """
    md_path, html_path = fleet_files.write(
        {"a": 1},
        tmp_path / "out",
        markdown=b"# caf\xff\n",
        html=bytearray(b"<p>\xff</p>"),
    )
    assert md_path.read_text(encoding="utf-8") == "# caf\ufffd\n"
    assert "\ufffd" in html_path.read_text(encoding="utf-8")


def test_override_object_with_exploding_str_falls_back_to_empty(tmp_path):
    """An override whose ``__str__`` raises writes an empty file.

    Bug found: non-string overrides went through a bare ``str(value)``
    that propagated whatever the object's ``__str__`` raised.
    """

    class BadStr:
        def __str__(self):
            raise RuntimeError("str boom")

    md_path, html_path = fleet_files.write(
        {"a": 1}, tmp_path / "out", markdown=BadStr(), html=12345
    )
    assert md_path.read_text(encoding="utf-8") == ""
    assert html_path.read_text(encoding="utf-8") == "12345"


def test_cyclic_and_deeply_nested_reports_do_not_hang(tmp_path):
    """Cyclic and deeply nested reports still produce both files quickly."""
    cyclic = {}
    cyclic["self"] = cyclic
    md_path, html_path = fleet_files.write(cyclic, tmp_path / "cyclic")
    assert md_path.exists() and html_path.exists()

    deep = {}
    cursor = deep
    for _ in range(250):
        nxt = {}
        cursor["x"] = nxt
        cursor = nxt
    md_path2, html_path2 = fleet_files.write(deep, tmp_path / "deep")
    assert md_path2.exists() and html_path2.exists()


def test_wrong_type_reports_via_keyword_do_not_crash(tmp_path):
    """Reports of any type (numbers, text, bytes, lists) still write files."""
    reports = [
        0,
        False,
        123,
        1.5,
        "text report",
        b"bytes-report",
        ["plain", "list"],
        {"nested": {"x": [1, None, True]}},
    ]
    for index, report in enumerate(reports):
        out = tmp_path / ("r%d" % index)
        md_path, html_path = fleet_files.write(report=report, directory=out)
        assert md_path.exists() and html_path.exists()


def test_main_single_string_arg_is_one_directory(tmp_path, monkeypatch):
    """``main("abc")`` creates ``abc``, not the single-character dir ``a``.

    Bug found: ``list("abc")`` split a bare string argument into
    characters, and ``list(b"bytes")`` into ints, so ``main`` created a
    directory named ``a`` (or crashed) instead of the given directory.
    """
    monkeypatch.chdir(tmp_path)
    assert fleet_files.main("abc") == 0
    assert (tmp_path / "abc").is_dir()
    assert not (tmp_path / "a").exists()

    assert fleet_files.main(b"bytes-dir") == 0
    assert (tmp_path / "bytes-dir").is_dir()

    assert fleet_files.main("nested/deeper") == 0
    assert (tmp_path / "nested" / "deeper").is_dir()

    # Missing or wrong-type input is exit code 2, not an exception.
    assert fleet_files.main("") == 2
    assert fleet_files.main([""]) == 2
    assert fleet_files.main([]) == 2
    assert fleet_files.main(123) == 2
    assert fleet_files.main([123]) == 2
    assert fleet_files.main([None]) == 2


def test_main_bad_targets_return_2_and_good_ones_0(tmp_path, monkeypatch):
    """``main`` returns 2 for unusable targets instead of raising.

    Bug found: ``main([str(existing_file)])`` propagated
    ``FileExistsError`` from ``mkdir`` as a traceback.
    """
    monkeypatch.chdir(tmp_path)
    target_file = tmp_path / "afile"
    target_file.write_text("x", encoding="utf-8")

    assert fleet_files.main([str(target_file)]) == 2
    assert fleet_files.main(["bad\x00dir"]) == 2
    assert target_file.read_text(encoding="utf-8") == "x"

    assert fleet_files.main([str(tmp_path / "good")]) == 0
    assert (tmp_path / "good").is_dir()
    assert fleet_files.main([Path(tmp_path / "path-object")]) == 0
    assert (tmp_path / "path-object").is_dir()
    # Any iterable of arguments works, including a generator.
    assert fleet_files.main(x for x in [str(tmp_path / "gen")]) == 0
    assert (tmp_path / "gen").is_dir()


def test_main_none_uses_sys_argv(tmp_path, monkeypatch):
    """``main(None)`` reads ``sys.argv[1:]`` (patched here, never real argv)."""
    monkeypatch.setattr(sys, "argv", ["prog", str(tmp_path / "from-argv")])
    assert fleet_files.main(None) == 0
    assert (tmp_path / "from-argv").is_dir()

    monkeypatch.setattr(sys, "argv", ["prog"])
    assert fleet_files.main(None) == 2
