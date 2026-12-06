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
