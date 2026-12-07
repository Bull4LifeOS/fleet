"""Tests for docs/howto/agents.md."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "howto" / "agents.md"

REQUIRED_MODULES = (
    "superleader/opencode_adapter.py",
    "superleader/claude_adapter.py",
    "superleader/codex_adapter.py",
    "superleader/aider_adapter.py",
)


def _doc_text():
    return DOC.read_text(encoding="utf-8")


def _worked_example():
    """Return the first fenced block after the Worked example heading."""
    text = _doc_text()
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.match(r"^#{1,6}\s*Worked example\s*$", line.strip(), re.IGNORECASE):
            start = i + 1
            break
    assert start is not None, "Worked example heading missing"
    in_block = False
    block = []
    for line in lines[start:]:
        if line.strip().startswith("```"):
            if in_block:
                break
            in_block = True
            continue
        if in_block:
            block.append(line)
    assert block, "no fenced block after Worked example"
    return "\n".join(block)


def test_doc_exists():
    assert DOC.is_file()


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 300 <= words <= 900, words


def test_page_names_each_adapter():
    """The page names all four landed adapters by their full module path."""
    text = _doc_text()
    for path in REQUIRED_MODULES:
        # The module the page claims must really be there to name.
        assert (ROOT / path).is_file(), path
        assert path in text, path


def test_named_modules_exist():
    """Every ``superleader/<name>.py`` path named in the page must exist."""
    text = _doc_text()
    names = set(re.findall(r"superleader/([A-Za-z_][A-Za-z0-9_]*)\.py", text))
    assert names, "doc names no modules"
    for name in names:
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name


def test_page_names_key_steps_and_statuses():
    text = _doc_text()
    assert "build_command" in text
    assert "shutil.which" in text
    assert "timeout" in text
    for status in ("done", "blocked", "failed"):
        assert re.search(r"\b%s\b" % status, text), status


def test_page_has_no_external_web_address():
    text = _doc_text()
    assert "http://" not in text
    assert "https://" not in text
    assert "www." not in text


def test_worked_example_writes_fake_executable_under_temp_folder():
    example = _worked_example()
    assert "TemporaryDirectory" in example or "tempfile" in example
    assert "write_text" in example
    assert "chmod" in example
    assert "fake" in example


def test_worked_example_passes_timeout_and_reports_done():
    example = _worked_example()
    assert re.search(r"timeout\s*=\s*\d+", example)
    assert "RESULT: done" in example
    assert "build_command" in example
    assert "shutil.which" in example
