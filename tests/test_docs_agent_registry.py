"""Tests for docs/howto/agent-registry.md.

The page explains choosing an agent by its registry name: what the known
names are (read from ``list_names()``, never a hard-coded count, because
new adapters add names to the registry), the alias rules, how
``build_command`` and ``run`` pass through ``get_adapter`` to the selected
adapter, what an unknown name does, and a fake-executable example that
starts no real agent.

These tests check that the page exists, names the registry's own functions,
names no ``superleader`` module path that is not on disk, carries no external
URL, reads its names from ``list_names()`` instead of pinning a count, and
stays inside the brief's 250-to-700 word band.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "howto" / "agent-registry.md"

#: The registry functions the page must name, matched as whole words.
REQUIRED_FUNCTIONS = ("list_names", "get_adapter", "build_command", "run")

#: Count words the page may not use to pin the size of the name list.
COUNT_WORDS = ("two", "three", "four", "five", "six")


def _doc_text():
    return DOC.read_text(encoding="utf-8")


def _example_block():
    """Return the first fenced python block after an "example" heading."""
    lines = _doc_text().splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.match(r"^#{1,6}\s+.*\bexample\b", line.strip(), re.IGNORECASE):
            start = i + 1
            break
    assert start is not None, "no example heading"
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
    assert block, "no fenced block after the example heading"
    return "\n".join(block)


def test_doc_exists():
    assert DOC.is_file()


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 250 <= words <= 700, words


def test_page_names_the_registry_functions():
    """The page names the four registry entry points the brief names."""
    text = _doc_text()
    for name in REQUIRED_FUNCTIONS:
        assert re.search(r"\b%s\b" % name, text), name


def test_page_names_the_registry_module():
    """The page points at the registry module itself."""
    text = _doc_text()
    assert "superleader/agent_registry.py" in text


def test_named_module_paths_exist():
    """Every ``superleader/<name>.py`` path the page prints is on disk."""
    text = _doc_text()
    names = set(re.findall(r"superleader/([A-Za-z_][A-Za-z0-9_]*)\.py", text))
    assert names, "doc names no modules"
    for name in names:
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name


def test_page_has_no_external_url():
    text = _doc_text()
    assert "http://" not in text
    assert "https://" not in text
    assert "www." not in text


def test_page_reads_known_names_from_list_names():
    """The name list is read from ``list_names()``, never a pinned count.

    A new adapter adds a name to the registry, so a page that states how
    many names there are is wrong the day another one lands.
    """
    text = _doc_text().lower()
    assert "list_names()" in text, "page must point readers at list_names()"
    for word in COUNT_WORDS:
        assert not re.search(r"\b%s\b" % word, text), word
    assert not re.search(r"\d+\s+(known\s+|landed\s+)?agents", text)


def test_page_explains_the_alias_rules():
    """The page names the aliases and how a name is matched."""
    text = _doc_text()
    assert "claude-code" in text
    assert "open-code" in text
    assert "case-insensitive" in text.lower()
    assert re.search(r"whitespace|strip", text.lower())


def test_page_shows_what_an_unknown_name_does():
    """A mistyped name raises, and the page says so."""
    text = _doc_text()
    assert "ValueError" in text
    assert "unknown agent" in text.lower()
    assert re.search(r"known agent|every known", text.lower())


def test_page_explains_passthrough_without_none_in_argv():
    """The page says who resolves the name and how a None executable defers.

    ``get_adapter`` resolves the name once; ``build_command`` and ``run``
    then hand the call to that adapter, and an omitted (``None``)
    executable leaves the adapter's own default in place rather than
    putting ``None`` into argv.
    """
    text = _doc_text()
    assert "get_adapter" in text
    assert "None" in text
    assert "default" in text.lower()
    assert "timeout" in text


def test_worked_example_builds_with_a_fake_executable():
    """The example writes a fake executable and never starts a real agent."""
    example = _example_block()
    assert "tempfile" in example or "TemporaryDirectory" in example
    assert "write_text" in example
    assert "chmod" in example
    assert "fake" in example
    assert "shutil.which" in example
    assert "build_command" in example
    # The example drives the registry by a name, alias spellings included.
    assert re.search(r"agent_registry\.(build_command|run)\(", example)
    assert "code" in example