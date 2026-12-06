"""Tests for docs/howto/briefs.md."""

import re
from pathlib import Path

import superleader.brief_lint as brief_lint

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "howto" / "briefs.md"


def _doc_text():
    return DOC.read_text(encoding="utf-8")


def test_doc_exists():
    assert DOC.is_file()


def test_named_modules_exist():
    text = _doc_text()
    names = set(re.findall(r"superleader/([A-Za-z_]+)\.py", text))
    assert names, "doc names no modules"
    for name in names:
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name


def _example_brief():
    text = _doc_text()
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.match(r"^#{1,6}\s*(Example brief|Worked example)\s*$", line.strip(), re.IGNORECASE):
            start = i + 1
            break
    assert start is not None, "Example brief heading missing"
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
    assert block, "no fenced block after Example brief"
    return "\n".join(block)


def test_example_brief_lints_clean():
    brief = _example_brief()
    assert brief_lint.lint(brief) == []
    assert brief_lint.lint(brief, repo_root=ROOT) == []


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 300 <= words <= 900, words
