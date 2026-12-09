"""Tests for docs/howto/shell-agent.md.

The page is the how-to for the plain shell adapter, so these tests check
that it exists, names only real kit modules, and covers the pieces the
brief names: the module ``superleader/shell_adapter.py``, the registry
name ``shell``, ``build_command``, the ``timeout``, and the three
statuses. They also check that the worked example needs nothing but
Python: a fake script under a temporary folder, no real agent and no
external address.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "howto" / "shell-agent.md"

STATUSES = ("done", "blocked", "failed")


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


def test_named_modules_exist():
    """Every ``superleader/<name>.py`` path named in the page must exist."""
    text = _doc_text()
    names = set(re.findall(r"superleader/([A-Za-z_][A-Za-z0-9_]*)\.py", text))
    assert names, "doc names no modules"
    for name in names:
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name


def test_page_names_the_shell_adapter_module():
    """The page names the module it teaches by its full path."""
    assert "superleader/shell_adapter.py" in _doc_text()


def test_page_names_the_registry_name():
    """The page says a config or command line names this adapter ``shell``."""
    text = _doc_text()
    assert re.search(r"\bshell\b", text), "registry name shell missing"
    assert "registry" in text


def test_page_names_build_command_and_the_built_argv():
    """The page shows ``build_command`` and the ``sh -c`` line it builds."""
    text = _doc_text()
    assert "build_command" in text
    assert '"-c"' in text
    assert "sh" in text


def test_page_shows_the_timeout():
    """The page tells the reader to pass an explicit numeric timeout."""
    text = _doc_text()
    assert "timeout" in text
    assert re.search(r"timeout\s*=\s*\d+", text)


def test_page_shows_the_three_statuses():
    """The page names the done, blocked and failed statuses."""
    text = _doc_text()
    for status in STATUSES:
        assert re.search(r"\b%s\b" % status, text), status


def test_page_has_no_external_web_address():
    text = _doc_text()
    assert "http://" not in text
    assert "https://" not in text
    assert "www." not in text


def test_worked_example_runs_with_only_python():
    """The example writes a fake script under a temp folder and runs it."""
    example = _worked_example()
    assert "TemporaryDirectory" in example or "tempfile" in example
    assert "write_text" in example
    assert "chmod" in example
    assert "fake" in example
    assert "RESULT:" in example


def test_worked_example_checks_the_shell_before_the_run():
    """The example checks the executable first, with ``shutil.which``."""
    example = _worked_example()
    assert "shutil.which" in example
    assert "build_command" in example
    assert "run(" in example
    assert re.search(r"timeout\s*=\s*\d+", example)


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 250 <= words <= 700, words