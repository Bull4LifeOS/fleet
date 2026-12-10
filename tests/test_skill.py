import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "superleader" / "SKILL.md"
CLI = ROOT / "superleader" / "cli.py"


def _front_matter(text):
    assert text.startswith("---")
    lines = text.splitlines()
    assert lines[0].strip() == "---"
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    assert end is not None, "missing closing front matter delimiter"
    fm = {}
    for line in lines[1:end]:
        if ":" in line:
            key, value = line.split(":", 1)
            fm[key.strip()] = value.strip()
    return fm


def test_front_matter_parses():
    text = SKILL.read_text(encoding="utf-8")
    fm = _front_matter(text)
    assert fm.get("name") == "superleader"
    assert fm.get("description")
    assert fm["description"].startswith("Use when")


def test_skill_commands_are_cli_commands():
    text = SKILL.read_text(encoding="utf-8")
    cli_src = CLI.read_text(encoding="utf-8")
    cli_commands = set(re.findall(r'if cmd == "([^"]+)"', cli_src))
    skill_commands = set(re.findall(r"`superleader\s+([A-Za-z0-9_-]+)", text))
    assert skill_commands, "skill names no commands"
    assert skill_commands <= cli_commands, (skill_commands - cli_commands)


def test_word_count_in_range():
    text = SKILL.read_text(encoding="utf-8")
    words = len(text.split())
    assert 300 <= words <= 900


def test_description_names_the_four_uses():
    text = SKILL.read_text(encoding="utf-8")
    fm = _front_matter(text)
    desc = fm["description"].lower()
    for needle in ("wak", "rank", "brief", "land"):
        assert needle in desc


# Patterns are assembled from pieces so this file never literally
# contains a home path, drive profile or email address itself.
_AT = chr(64)
_BS = chr(92)
_LEAK_RE = re.compile("|".join([
    "[A-Za-z]:" + "[" + _BS * 2 + "/]Users[" + _BS * 2 + "/]",
    "/" + "home" + "/[A-Za-z]",
    "/" + "Users" + "/[A-Za-z]",
    "[^" + _AT + r"\s]+" + _AT + r"[^" + _AT + r"\s]+\.[A-Za-z]{2,}",
]))


def _leak_hits(root):
    """Leak locations (path:line, no line content) in top-level *.md docs.

    Scans the direct *.md children of a directory for home-directory
    paths, drive profiles and email addresses, so a future leak in a
    shipped skill doc fails a test here instead of a landing review.
    Subdirectories are not scanned: each tree has its own owner.
    """
    root = Path(root)
    hits = []
    for path in sorted(root.glob("*.md")):
        for n, line in enumerate(
                path.read_text(encoding="utf-8").splitlines(), 1):
            if _LEAK_RE.search(line):
                hits.append("%s:%d" % (path.name, n))
    return hits


def test_leak_hits_flags_synthetic_leaks(tmp_path):
    # Exemplars are assembled at runtime so this test file itself stays
    # clean under the same sweep it enforces.
    at, bs = chr(64), chr(92)
    (tmp_path / "leaks.md").write_text("\n".join([
        "see /" + "home" + "/someone/notes.md",
        "mail a" + at + "b.example for details",
        "open C:" + bs + "Users" + bs + "someone" + bs + "notes.md",
    ]), encoding="utf-8")
    (tmp_path / "clean.md").write_text("a plain doc, no leaks\n", encoding="utf-8")
    assert _leak_hits(tmp_path) == ["leaks.md:1", "leaks.md:2", "leaks.md:3"]


def test_top_level_skill_docs_have_no_leaks():
    assert _leak_hits(SKILL.parent) == []
