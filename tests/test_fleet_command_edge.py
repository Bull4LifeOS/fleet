"""Edge cases for superleader.fleet_command: messy input must not crash it.

Tests that found a bug say so in their docstring ("Bug found: ..."); the
rest pin behaviour that was already correct.
"""

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_command as fc


def test_empty_rows_and_missing_events_write_outputs(tmp_path, capsys):
    """Pin: an empty board and no events file still produce both reports."""
    rows_path = tmp_path / "rows.json"
    rows_path.write_text("[]")
    out_dir = tmp_path / "out"
    rc = fc.main(["--rows", str(rows_path), "--out", str(out_dir)])
    out = capsys.readouterr()
    assert rc == 0, out.err
    assert (out_dir / "fleet.md").is_file()
    assert (out_dir / "fleet.html").is_file()


def test_missing_and_empty_events_are_empty_log(tmp_path):
    """Pin: missing, empty, and whitespace-only event logs read as []."""
    assert fc._read_events_file(None) == []
    assert fc._read_events_file(tmp_path / "nope.jsonl") == []
    empty = tmp_path / "empty.jsonl"
    empty.write_text("")
    assert fc._read_events_file(empty) == []
    blank = tmp_path / "blank.jsonl"
    blank.write_text("  \n\n")
    assert fc._read_events_file(blank) == []


def test_empty_rows_file_exits_nonzero(tmp_path, capsys):
    """Pin: a zero-byte rows file is a clean error (rc 2), not a crash."""
    rows_path = tmp_path / "rows.json"
    rows_path.write_text("")
    rc = fc.main(["--rows", str(rows_path), "--out", str(tmp_path / "out")])
    out = capsys.readouterr()
    assert rc == 2
    assert out.err.strip() != ""


def test_rows_path_that_is_a_directory_exits_nonzero(tmp_path, capsys):
    """Pin: a directory passed as the rows file is a clean error, not a crash."""
    rc = fc.main(["--rows", str(tmp_path), "--out", str(tmp_path / "out")])
    out = capsys.readouterr()
    assert rc == 2
    assert out.err.strip() != ""


def test_bom_prefixed_rows_and_events_are_read(tmp_path):
    """Bug found: files saved with a UTF-8 BOM (common from Windows editors)
    were rejected as rows, and the first BOM-prefixed JSONL event was lost.
    """
    rows_path = tmp_path / "rows.json"
    rows_path.write_bytes(b'\xef\xbb\xbf[{"id": "1", "status": "open"}]')
    assert fc._read_rows_file(rows_path) == [{"id": "1", "status": "open"}]
    events_path = tmp_path / "events.jsonl"
    events_path.write_bytes(b'\xef\xbb\xbf{"t": 1, "agent": "a"}\n{"t": 2, "agent": "a"}\n')
    assert fc._read_events_file(events_path) == [
        {"t": 1, "agent": "a"},
        {"t": 2, "agent": "a"},
    ]


def test_non_utf8_events_degrade_to_empty(tmp_path):
    """Bug found: a non-UTF-8 events file raised UnicodeDecodeError instead
    of degrading to an empty log like other unreadable event files.
    """
    events_path = tmp_path / "events.bin"
    events_path.write_bytes(b"\xff\xfe{\"t\": 1}")
    assert fc._read_events_file(events_path) == []


def test_wrong_typed_paths_do_not_crash(tmp_path):
    """Bug found: _read_rows_file(None) raised TypeError and
    _read_events_file(123) raised TypeError, instead of the documented
    ValueError / empty-log handling.
    """
    import pytest

    with pytest.raises(ValueError):
        fc._read_rows_file(None)
    with pytest.raises(ValueError):
        fc._read_rows_file(123)
    assert fc._read_events_file(123) == []
    assert fc._read_events_file(None) == []


def test_windows_style_paths_do_not_crash(tmp_path, monkeypatch):
    """Pin: Windows-style backslash paths are handled without crashing:
    missing ones follow the usual missing-file handling, and backslash
    separators in an output path still produce both files.
    """
    import pytest

    assert fc._read_events_file(r"data\events.json") == []
    with pytest.raises(ValueError):
        fc._read_rows_file(r"data\rows.json")
    monkeypatch.setattr(fc, "fleet_files", None)
    out_dir = tmp_path / r"nested\out"
    md_path, html_path = fc._write_outputs(str(out_dir), {}, "m", "h")
    assert md_path.is_file()
    assert html_path.is_file()


def test_unicode_and_very_long_title(tmp_path, monkeypatch):
    """Pin: unicode and very long row text flow through to both reports."""
    monkeypatch.setattr(fc, "fleet_data", None)
    monkeypatch.setattr(fc, "fleet_markdown", None)
    monkeypatch.setattr(fc, "fleet_html", None)
    monkeypatch.setattr(fc, "fleet_files", None)
    rows_path = tmp_path / "rows.json"
    rows = [{"id": "u1", "status": "open", "title": "café ☃ " + "é" * 10000}]
    rows_path.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
    out_dir = tmp_path / "out"
    rc = fc.main(["--rows", str(rows_path), "--out", str(out_dir)])
    assert rc == 0
    md_text = (out_dir / "fleet.md").read_text(encoding="utf-8")
    assert len(md_text) > 5000
    assert "caf" in md_text
    assert (out_dir / "fleet.html").is_file()


def test_wrong_typed_argv_do_not_crash(capsys):
    """Bug found: main(123) raised TypeError, main("--rows x") was split
    into characters, _parse_args(None) raised TypeError, and a non-string
    --agents value raised AttributeError.
    """
    parsed, err = fc._parse_args(None)
    assert parsed is None and err is not None
    parsed, err = fc._parse_args(123)
    assert parsed is None and err is not None
    parsed, err = fc._parse_args("--rows x")
    assert parsed is None and err is not None
    parsed, err = fc._parse_args(["--rows", "x", "--agents", 123])
    assert parsed is None and "bad agents" in err
    assert fc.main(123) == 2
    assert fc.main("--rows x") == 2
    capsys.readouterr()


def test_now_boundary_values(tmp_path, capsys):
    """Bug found: --now inf, --now nan, and --now 1e9999 (which overflows to
    inf) were accepted, putting non-finite values into the report. Finite
    boundary values 0 and negatives stay accepted.
    """
    parsed, err = fc._parse_args(["--rows", "x", "--now", "0"])
    assert err is None and parsed["now"] == 0
    parsed, err = fc._parse_args(["--rows", "x", "--now", "-5"])
    assert err is None and parsed["now"] == -5
    for bad in ("inf", "-inf", "nan", "1e9999", "not-a-number"):
        parsed, err = fc._parse_args(["--rows", "x", "--now", bad])
        assert parsed is None and "bad now" in err, bad
    rows_path = tmp_path / "rows.json"
    rows_path.write_text("[]")
    rc = fc.main(["--rows", str(rows_path), "--now", "inf", "--out", str(tmp_path / "out")])
    assert rc == 2
    capsys.readouterr()


def test_missing_flag_values_and_unknown_options(tmp_path, capsys):
    """Pin: every value flag without a value, unknown flags, and the
    --flag=value form are usage errors (rc 2 via main), never crashes.
    """
    for flag in ("--rows", "--events", "--out", "--now", "--agents", "--config"):
        parsed, err = fc._parse_args([flag])
        assert parsed is None and err.startswith("usage:"), flag
    parsed, err = fc._parse_args(["--bogus"])
    assert parsed is None and "unknown option" in err
    rows_path = tmp_path / "rows.json"
    rows_path.write_text("[]")
    assert fc.main(["--rows", str(rows_path), "--bogus"]) == 2
    assert fc.main(["--rows=" + str(rows_path)]) == 2
    capsys.readouterr()


def test_agents_parsing_edges():
    """Pin: --agents trims blanks and empty entries; an empty value is []."""
    parsed, err = fc._parse_args(["--rows", "x", "--agents", " a, b ,,c "])
    assert err is None and parsed["agents"] == ["a", "b", "c"]
    parsed, err = fc._parse_args(["--rows", "x", "--agents", ""])
    assert err is None and parsed["agents"] == []


def test_build_report_collector_failure_falls_back(monkeypatch):
    """Bug found: a fleet_data collector raising anything but TypeError
    (e.g. RuntimeError on malformed rows) crashed _build_report instead of
    falling back to the plain report.
    """
    class Boom:
        def collect(self, *args, **kwargs):
            raise RuntimeError("simulated collector failure")

    monkeypatch.setattr(fc, "fleet_data", Boom())
    rows = [{"id": "1", "status": "open"}]
    report = fc._build_report(rows, [{"t": 1}], 0, ["a"])
    assert report["rows"] == rows


def test_build_report_wrong_typed_inputs_fall_back_empty(monkeypatch):
    """Bug found: with no fleet_data, _build_report(123, ...) raised
    TypeError and _build_report("abc", ...) split the string into
    characters, instead of treating wrong types as empty.
    """
    monkeypatch.setattr(fc, "fleet_data", None)
    report = fc._build_report(123, "ev", 0, {"a": 1})
    assert report["rows"] == []
    assert report["events"] == []
    assert report["agents"] == []
    report = fc._build_report(("r1",), [], 0, [])
    assert report["rows"] == ["r1"]


def test_render_module_raising_on_access_or_call():
    """Bug found: a render module whose attributes raise on access crashed
    _render; a renderer raising on call is pinned to return None too.
    """
    class EvilAccess:
        def __getattr__(self, name):
            raise RuntimeError("simulated attribute failure")

    assert fc._render(EvilAccess(), {}, [], []) is None

    class RaisingRender:
        def render(self, report):
            raise RuntimeError("simulated render failure")

    assert fc._render(RaisingRender(), {}, [], []) is None

    class WeirdDir:
        def __dir__(self):
            return [123, None, "render"]

    assert fc._render(WeirdDir(), {}, [], []) is None


def test_fallback_mixed_keys_and_circular_reports():
    """Bug found: _fallback_markdown/_fallback_html raised TypeError on
    mixed int/str keys (sort_keys) and ValueError on circular reports.
    """
    mixed = {1: "one", "b": "two"}
    assert "one" in fc._fallback_markdown(mixed)
    assert "one" in fc._fallback_html(mixed)
    circular = {}
    circular["self"] = circular
    assert "unserializable" in fc._fallback_markdown(circular)
    assert "unserializable" in fc._fallback_html(circular)


def test_write_outputs_bad_dir_and_text_types(tmp_path, monkeypatch):
    """Bug found: _write_outputs(None, ...) raised TypeError, and non-string
    md/html text raised TypeError in the manual writer, instead of a clean
    ValueError / coerced text.
    """
    import pytest

    with pytest.raises(ValueError):
        fc._write_outputs(None, {}, "", "")
    monkeypatch.setattr(fc, "fleet_files", None)
    out_dir = tmp_path / "out"
    md_path, html_path = fc._write_outputs(str(out_dir), {}, 123, b"hello")
    assert md_path.read_text(encoding="utf-8") == "123"
    assert html_path.read_text(encoding="utf-8") == "hello"


def test_write_outputs_injected_io_failure_cleans_temps(tmp_path, monkeypatch):
    """Bug found: when writing the temp outputs failed, a partial temp file
    was left behind in the output directory.
    """
    import pytest

    def boom(self, *args, **kwargs):
        raise OSError("simulated disk failure")

    monkeypatch.setattr(fc, "fleet_files", None)
    monkeypatch.setattr(Path, "write_text", boom)
    out_dir = tmp_path / "out"
    with pytest.raises(OSError):
        fc._write_outputs(str(out_dir), {}, "m", "h")
    assert out_dir.is_dir()
    assert list(out_dir.glob("*.tmp")) == []
    assert not (out_dir / "fleet.md").exists()
    assert not (out_dir / "fleet.html").exists()


def test_main_out_dir_under_a_file_exits_nonzero(tmp_path, capsys):
    """Pin: an output path under an existing file fails cleanly (rc 2)."""
    blocker = tmp_path / "blocker"
    blocker.write_text("not a directory")
    rows_path = tmp_path / "rows.json"
    rows_path.write_text("[]")
    rc = fc.main(["--rows", str(rows_path), "--out", str(blocker / "sub")])
    out = capsys.readouterr()
    assert rc == 2
    assert out.err.strip() != ""


def test_main_board_mode_injected_config_failure(tmp_path, capsys, monkeypatch):
    """Pin: a failing board config load in --board mode is rc 2, not a crash."""
    class FakeConfig:
        def load(self, path=None):
            raise OSError("simulated config failure")

    monkeypatch.setattr(fc, "_config_mod", FakeConfig())
    monkeypatch.setattr(fc, "_board_mod", object())
    rc = fc.main(["--board", "--out", str(tmp_path / "out")])
    out = capsys.readouterr()
    assert rc == 2
    assert "simulated config failure" in out.err


def test_rows_wrapper_and_single_row_shapes(tmp_path):
    """Pin: {"rows": [...]} unwraps, a bare row object becomes a one-row
    list, and a scalar JSON document is rejected with ValueError.
    """
    import pytest

    wrapped = tmp_path / "wrapped.json"
    wrapped.write_text(json.dumps({"rows": [{"id": "1"}]}))
    assert fc._read_rows_file(wrapped) == [{"id": "1"}]
    single = tmp_path / "single.json"
    single.write_text(json.dumps({"id": "2", "status": "open"}))
    assert fc._read_rows_file(single) == [{"id": "2", "status": "open"}]
    scalar = tmp_path / "scalar.json"
    scalar.write_text("42")
    with pytest.raises(ValueError):
        fc._read_rows_file(scalar)


def test_events_json_and_jsonl_shapes(tmp_path):
    """Pin: JSON arrays keep only dict events; JSONL skips bad lines and
    non-dict values; a directory path reads as an empty log.
    """
    arr = tmp_path / "events.json"
    arr.write_text(json.dumps([{"t": 1}, 42, "x", {"t": 2}]))
    assert fc._read_events_file(arr) == [{"t": 1}, {"t": 2}]
    jsonl = tmp_path / "events.jsonl"
    jsonl.write_text('{"t": 1}\nnot json\n[1, 2]\n{"t": 2}\n')
    assert fc._read_events_file(jsonl) == [{"t": 1}, {"t": 2}]
    assert fc._read_events_file(tmp_path) == []


def test_main_no_args_and_help(capsys):
    """Pin: no arguments is rc 2 with usage on stderr; --help is rc 0."""
    assert fc.main([]) == 2
    out = capsys.readouterr()
    assert "usage:" in out.err
    assert fc.main(["--help"]) == 0
    out = capsys.readouterr()
    assert "usage:" in out.out
