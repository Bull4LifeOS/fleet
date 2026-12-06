import re
from pathlib import Path

from superleader import brief_lint

ROOT = Path(__file__).resolve().parents[1]
BACKLOG = ROOT / "docs" / "BACKLOG.md"
ALLOWED = ("superleader/", "tests/", "docs/", "examples/", "skills/")


def parse_entries(text):
    entries = []
    current = None
    for line in text.splitlines():
        match = re.match(r"^## (SL-NEXT-\d+)\s+(.+?)\s*$", line)
        if match:
            if current is not None:
                entries.append(current)
            current = {"id": match.group(1), "title": match.group(2), "body": []}
        elif current is not None:
            current["body"].append(line)
    if current is not None:
        entries.append(current)
    for entry in entries:
        entry["body"] = "\n".join(entry["body"]).strip()
    return entries


def files_of(entry):
    match = re.search(r"FILES:(.*?)(?:\nCHECK:|\Z)", entry["body"], re.S)
    assert match is not None, "missing FILES in %s" % entry["id"]
    raw = match.group(1)
    tokens = [token.strip().rstrip(",") for token in re.split(r"[\s,]+", raw)]
    return [token for token in tokens if token]


def test_entry_count():
    text = BACKLOG.read_text(encoding="utf-8")
    entries = parse_entries(text)
    assert len(entries) == 25


def test_titles_unique():
    text = BACKLOG.read_text(encoding="utf-8")
    entries = parse_entries(text)
    titles = [entry["title"] for entry in entries]
    assert len(titles) == len(set(titles))


def test_each_entry_lints():
    text = BACKLOG.read_text(encoding="utf-8")
    entries = parse_entries(text)
    for entry in entries:
        problems = brief_lint.lint(entry["body"])
        assert problems == [], (entry["id"], problems)


def test_files_only_allowed_folders():
    text = BACKLOG.read_text(encoding="utf-8")
    entries = parse_entries(text)
    for entry in entries:
        for name in files_of(entry):
            assert any(name.startswith(prefix) for prefix in ALLOWED), (entry["id"], name)
