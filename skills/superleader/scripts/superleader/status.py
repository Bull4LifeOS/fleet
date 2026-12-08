"""Report the skill's version, folder, scripts, and whether every file SKILL.md names exists."""
import pathlib
import re

from . import __version__


def check(root):
    root = pathlib.Path(root)
    skill = root / "SKILL.md"
    text = skill.read_text(encoding="utf-8") if skill.exists() else ""
    named = sorted(set(re.findall(r"(?:references|evals|scripts)/[\w./-]+\.(?:md|py)", text)))
    missing = [n for n in named if not (root / n).exists()]
    if not skill.exists():
        missing.insert(0, "SKILL.md")
    scripts = sorted(f.name for f in (root / "scripts").glob("*.py")) if (root / "scripts").is_dir() else []
    return {"version": __version__, "folder": str(root), "scripts": scripts, "named": named, "missing": missing}


def render(r):
    lines = ["version %s" % r["version"], "folder %s" % r["folder"], "scripts %s" % (", ".join(r["scripts"]) or "none")]
    for n in r["named"]:
        lines.append("%s %s" % ("MISSING" if n in r["missing"] else "ok     ", n))
    if "SKILL.md" in r["missing"]:
        lines.append("MISSING SKILL.md")
    return lines
