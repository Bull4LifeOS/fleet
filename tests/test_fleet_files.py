import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_files


def test_imports_without_renderers():
    # Module imports even when renderers are absent.
    assert hasattr(fleet_files, "write")


def test_creates_missing_directory(tmp_path):
    out = tmp_path / "missing" / "nested"
    assert not out.exists()
    md_path, html_path = fleet_files.write({"rows": []}, out)
    assert out.exists() and out.is_dir()
    assert md_path.exists()
    assert html_path.exists()
    assert md_path.name == "fleet.md"
    assert html_path.name == "fleet.html"


def test_overwrites_existing_files(tmp_path):
    out = tmp_path / "out"
    out.mkdir()
    (out / "fleet.md").write_text("old md", encoding="utf-8")
    (out / "fleet.html").write_text("old html", encoding="utf-8")
    md_path, html_path = fleet_files.write({"x": 1}, out)
    # Files replaced; content no longer the stale text.
    assert "old md" not in md_path.read_text(encoding="utf-8")
    assert "old html" not in html_path.read_text(encoding="utf-8")


def test_returned_paths_usable(tmp_path):
    out = tmp_path / "d"
    result = fleet_files.write_files({"a": 2}, directory=out)
    assert isinstance(result, tuple) and len(result) == 2
    md_path, html_path = result
    assert Path(md_path).exists()
    assert Path(html_path).exists()


def test_positional_directory_first(tmp_path):
    out = tmp_path / "d2"
    md_path, html_path = fleet_files.write(out, {"a": 2})
    assert md_path.exists() and html_path.exists()


def test_override_strings(tmp_path):
    out = tmp_path / "d3"
    md_path, html_path = fleet_files.write(
        {"a": 2}, out, markdown="# custom\n", html="<p>custom</p>"
    )
    assert md_path.read_text(encoding="utf-8") == "# custom\n"
    assert html_path.read_text(encoding="utf-8") == "<p>custom</p>"
