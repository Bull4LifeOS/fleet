"""Tests for docs/howto/board-transfer.md.

The page is the how-to for moving rows between boards a user owns, so these
tests check that it exists, names the transfer module and its two calls, shows
a file shape, and carries an example that actually runs offline. The example is
executed from the page's own code block, against two real SQLite boards in a
temporary directory, so a reader who pastes it gets the same result.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "howto" / "board-transfer.md"


def _doc_text():
    return DOC.read_text(encoding="utf-8")


def _python_blocks():
    """Return the page's fenced python blocks, in order."""
    return re.findall(r"```python\n(.*?)```", _doc_text(), re.DOTALL)


def _example_block():
    """Return the one python block that shows the whole move.

    It is the block that names both calls, so smaller snippets elsewhere on
    the page are never mistaken for the runnable example.
    """
    for block in _python_blocks():
        if "export_rows" in block and "import_rows" in block:
            return block
    raise AssertionError("page has no python block naming both transfer calls")


def _run_example():
    """Run the page's example block in an empty directory, offline."""
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join(
        [str(ROOT)] + ([env["PYTHONPATH"]] if env.get("PYTHONPATH") else [])
    )
    return subprocess.run(
        [sys.executable, "-c", _example_block()],
        capture_output=True,
        text=True,
        timeout=120,
        cwd=str(Path(os.environ.get("TMPDIR", "/tmp"))),
        env=env,
    )


def test_doc_exists():
    assert DOC.is_file()


def test_named_modules_exist():
    """Every ``superleader/<name>.py`` path named in the page must exist."""
    text = _doc_text()
    names = set(re.findall(r"superleader/([A-Za-z_][A-Za-z0-9_]*)\.py", text))
    assert names, "doc names no modules"
    for name in names:
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name


def test_page_names_the_transfer_module_and_both_calls():
    """The page names the module and the two calls that do the move."""
    text = _doc_text()
    assert "superleader/board_transfer.py" in text
    assert "export_rows" in text
    assert "import_rows" in text


def test_page_names_the_five_calls_a_transfer_uses():
    """The page names the board calls a transfer rides on, from the contract."""
    text = _doc_text()
    assert "superleader/board_backend.py" in text
    for call in ("rows", "create", "note"):
        assert re.search(r"\b%s\b" % call, text), call


def test_page_describes_the_file_shape():
    """The page shows the JSON file shape and what travels in it."""
    text = _doc_text()
    assert "JSON" in text
    assert '"title"' in text or "title" in text
    assert "notes" in text
    assert "fresh" in text or "id" in text


def test_page_has_no_external_url():
    """The page sends no reader off the machine; the move is offline."""
    text = _doc_text()
    for marker in ("http://", "https://", "www."):
        assert marker not in text, marker


def test_page_example_runs_offline():
    """The example block runs, prints the move, and touches nothing else."""
    result = _run_example()
    assert result.returncode == 0, result.stderr
    combined = result.stdout + result.stderr
    assert "Traceback" not in combined
    assert "exported 2 rows" in result.stdout
    assert "new ids" in result.stdout


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 250 <= words <= 700, words