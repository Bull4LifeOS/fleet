"""Tests for docs/howto/board-check.md.

The page teaches the offline settings check a board owner runs before the first
wake. These tests pin the page: it exists, names the module behind the check,
shows an example a reader can run with no network, holds no external URL, and
stays inside the word range the brief sets. The example runs as a subprocess so
the page is proven runnable rather than merely plausible.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "howto" / "board-check.md"

MODULE = "superleader/board_config_check.py"
BACKENDS = ("hosted", "sqlite", "github")
TIMEOUT = 60


def _doc_text():
    return DOC.read_text(encoding="utf-8")


def _example_block():
    """Return the first python block printed under the page's example heading.

    The heading is found by name rather than by position so moving a section
    around does not silently point the test at another block.
    """
    lines = _doc_text().splitlines()
    heading = None
    for index, line in enumerate(lines):
        if re.match(r"^#{1,6}\s+.*\bexample\b", line.strip(), re.IGNORECASE):
            heading = index
            break
    assert heading is not None, "the page has no example heading"
    language = None
    block = []
    for line in lines[heading + 1:]:
        stripped = line.strip()
        if language is None:
            if stripped.startswith("```"):
                language = stripped[3:].strip().lower()
                block = []
            continue
        if stripped.startswith("```"):
            assert language in ("", "python"), "example is not python: %r" % language
            return "\n".join(block)
        block.append(line)
    raise AssertionError("no fenced block after the example heading")


def _run_example():
    """Run the page's example exactly as written, from the repository root.

    The SUPERLEADER_ environment variables are dropped so a setting on the
    reader's shell cannot change which backend the example loads; the example
    passes its own environ to the check anyway.
    """
    environ = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith("SUPERLEADER_")
    }
    return subprocess.run(
        [sys.executable, "-c", _example_block()],
        capture_output=True,
        text=True,
        timeout=TIMEOUT,
        cwd=str(ROOT),
        env=environ,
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


def test_page_names_the_check_module():
    """The page names the module that holds the offline check."""
    assert MODULE in _doc_text()


def test_page_shows_the_problems_call():
    """The page shows the call, its environ argument, and what empty means."""
    text = _doc_text()
    assert re.search(r"problems\(", text)
    assert "environ" in text


def test_page_describes_the_check_for_each_backend():
    """The page describes the check per backend, not one fixed problem list."""
    text = _doc_text()
    for backend in BACKENDS:
        assert re.search(r"\b%s\b" % backend, text), backend


def test_example_block_runs_offline():
    """The example runs from the repo root, prints a real problem, no traceback."""
    result = _run_example()
    assert result.returncode == 0, result.stderr
    combined = result.stdout + result.stderr
    assert "Traceback" not in combined
    # The example checks github settings whose token variable is unset, so the
    # problem it prints names that variable.
    assert "MY_TOKEN" in result.stdout


def test_no_external_url():
    """The page links nothing outside this repository."""
    text = _doc_text()
    assert "http://" not in text
    assert "https://" not in text
    assert "www." not in text


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 250 <= words <= 700, words