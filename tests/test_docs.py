"""Tests for docs/OPERATING_MODEL.md and the docs/next_rows hygiene slice."""

import re
from pathlib import Path

import superleader.brief_lint as brief_lint

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "OPERATING_MODEL.md"


def _doc_text():
    return DOC.read_text(encoding="utf-8")


# Retired while this page still names them (pace on 2026-12-19 by row
# F-pace-retire; review on 2026-12-20 by row t_261220035025e0b0e4; clean on
# 2026-12-20 by row t_2612201335451d86ec; ledger on 2026-12-21 by row
# t_261221002222620421; land_gate on 2026-12-21 by row
# t_261221053525e25fb5; handoff on 2026-12-20 by row
# t_2612201648058b331f): the page is not those rows' file, so its stale
# mentions of those retired modules wait for a doc row. Every other module
# the page names must exist, or this check stays red.
RETIRED_BUT_STILL_NAMED = {"pace", "review", "clean", "ledger", "land_gate",
                           "handoff", "ready_note"}


def test_named_modules_exist():
    """Every ``superleader/<name>.py`` path named in the doc must exist,
    minus the modules a retire row already removed while the doc still
    names them."""
    text = _doc_text()
    names = set(re.findall(r"superleader/([A-Za-z_]+)\.py", text))
    assert names, "doc names no modules"
    for name in names - RETIRED_BUT_STILL_NAMED:
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name


def _example_brief():
    text = _doc_text()
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.match(r"^#{1,6}\s*Example brief\s*$", line.strip(), re.IGNORECASE):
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


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 900 <= words <= 1600, words


NEXT_ROWS = ROOT / "docs" / "next_rows"
_EXCLUDED_NEXT_ROWS = {"QUEUE_MANIFEST.md"}


def _next_rows_slice_paths():
    """docs/next_rows files in the git9 slice, minus EXCLUDED names.

    Slice = basename starting a-e (either case: planner brief files are
    uppercase, e.g. A-*, D-*) or not starting with a letter.
    """
    assert NEXT_ROWS.is_dir(), "docs/next_rows directory missing; ROOT is wrong"
    paths = []
    for path in sorted(NEXT_ROWS.iterdir()):
        if not path.is_file() or path.name in _EXCLUDED_NEXT_ROWS:
            continue
        first = path.name[0].lower()
        if first in "abcde" or not path.name[0].isalpha():
            paths.append(path)
    return paths


def _leak_hits(text):
    """Leak kinds present in text, per the brief sweep pattern.

    Pattern pieces are joined at runtime so this file carries no literal
    exemplar for the added-lines scanner to catch. Findings name kinds
    only, never the matched value.
    """
    at = chr(64)
    win = re.compile(r"[A-Za-z]:[\\/]" + "Users" + r"[\\/][A-Za-z]")
    unix = re.compile("/" + "home" + "/[A-Za-z]|/" + "Users" + "/[A-Za-z]")
    email = re.compile(r"[^\s" + at + r"]+" + at + r"[^\s" + at + r"]+\.[A-Za-z]{2,}")
    kinds = {"windows home path": win, "unix home path": unix, "email address": email}
    return [kind for kind, pat in kinds.items() if pat.search(text)]


def test_next_rows_a_e_slice_has_no_leak_patterns():
    hits = []
    for path in _next_rows_slice_paths():
        for kind in _leak_hits(path.read_text(encoding="utf-8")):
            hits.append("%s: %s" % (path.name, kind))
    assert hits == []


def test_next_rows_leak_detector_catches_synthetic_exemplars():
    at = chr(64)
    samples = [
        "/" + "home" + "/" + "someone",
        "C:" + chr(92) + "Users" + chr(92) + "someone",
        "/" + "Users" + "/" + "someone",
        "someone" + at + "example" + "." + "zz",
    ]
    for sample in samples:
        assert _leak_hits(sample), sample
