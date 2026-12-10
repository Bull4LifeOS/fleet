import re
from pathlib import Path

from superleader import status, __main__ as cli

def make(tmp_path, with_ref=True):
    (tmp_path / "references").mkdir()
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "sl.py").write_text("")
    (tmp_path / "SKILL.md").write_text("see references/a.md and references/b.md\n")
    (tmp_path / "references" / "a.md").write_text("x")
    if with_ref:
        (tmp_path / "references" / "b.md").write_text("x")
    return tmp_path

def test_ok(tmp_path):
    r = status.check(make(tmp_path))
    assert r["missing"] == [] and "sl.py" in r["scripts"]

def test_missing(tmp_path):
    r = status.check(make(tmp_path, with_ref=False))
    assert r["missing"] == ["references/b.md"]

def test_cli_exit(tmp_path, capsys):
    d = make(tmp_path, with_ref=False)
    assert cli.main(["status", "--root", str(d)]) == 1
    (d / "references" / "b.md").write_text("x")
    assert cli.main(["status", "--root", str(d)]) == 0
    assert "version" in capsys.readouterr().out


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
    """Leak locations (path:line, no line content) in a skill tree.

    Scans the shipped *.md/*.py files under evals/ and scripts/ for
    home-directory paths, drive profiles and email addresses, so a
    future leak fails a test here instead of a landing review.
    """
    root = Path(root)
    hits = []
    for sub in ("evals", "scripts"):
        for path in sorted((root / sub).rglob("*")):
            if path.is_file() and path.suffix in (".md", ".py"):
                for n, line in enumerate(
                        path.read_text(encoding="utf-8").splitlines(), 1):
                    if _LEAK_RE.search(line):
                        hits.append("%s:%d" % (path.relative_to(root), n))
    return hits


def test_leak_hits_flags_synthetic_leaks(tmp_path):
    # Leak exemplars are assembled at runtime so this guard file itself
    # stays clean under the same sweep it enforces.
    at, bs = chr(64), chr(92)
    (tmp_path / "evals").mkdir()
    (tmp_path / "evals" / "x.md").write_text(
        "see " + "/" + "home" + "/someuser/notes\n"
        + "mail a" + at + "b.example.com now\n"
        + "path C:" + bs + "Users" + bs + "someuser" + bs + "f.txt\n"
        + "nothing here\n")
    assert _leak_hits(tmp_path) == ["evals/x.md:1", "evals/x.md:2", "evals/x.md:3"]


def test_shipped_skill_tree_has_no_leaks():
    # The shipped tree under evals/ and scripts/ must carry no home
    # paths, drive profiles or email addresses (hygiene sweep guard).
    skill_root = Path(__file__).resolve().parents[2]
    assert (skill_root / "evals" / "rubric.md").is_file()
    assert (skill_root / "scripts" / "sl.py").is_file()
    assert _leak_hits(skill_root) == []
