"""Tests for the SuperLeader kit packaging metadata."""

import importlib
import pathlib
import re
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _pyproject():
    with (ROOT / "pyproject.toml").open("rb") as handle:
        return tomllib.load(handle)


def _root_config_paths():
    """Repo-root config files in the git5 hygiene slice (extensions only)."""
    exts = {".toml", ".yml", ".yaml", ".json"}
    return sorted(p for p in ROOT.iterdir() if p.is_file() and p.suffix in exts)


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


def test_name():
    data = _pyproject()
    assert data["project"]["name"] == "superleader"


def test_version_matches_package():
    from superleader import __version__

    data = _pyproject()
    assert data["project"]["version"] == __version__


def test_console_script_target():
    data = _pyproject()
    scripts = data["project"]["scripts"]
    assert scripts["superleader"] == "superleader.cli:main"


def test_root_configs_have_no_leak_patterns():
    paths = _root_config_paths()
    assert paths, "no repo-root config files found; ROOT is wrong"
    hits = []
    for path in paths:
        for kind in _leak_hits(path.read_text(encoding="utf-8")):
            hits.append("%s: %s" % (path.name, kind))
    assert hits == []


def test_leak_detector_catches_synthetic_exemplars():
    at = chr(64)
    samples = [
        "/" + "home" + "/" + "someone",
        "C:" + chr(92) + "Users" + chr(92) + "someone",
        "/" + "Users" + "/" + "someone",
        "someone" + at + "example" + "." + "zz",
    ]
    for sample in samples:
        assert _leak_hits(sample), sample


def test_all_modules_import():
    package_dir = ROOT / "superleader"
    for path in sorted(package_dir.glob("*.py")):
        module_name = "superleader" if path.name == "__init__.py" else "superleader." + path.stem
        try:
            importlib.import_module(module_name)
        except SystemExit:
            # ``__main__.py`` runs the CLI while being imported; that is expected.
            if path.name != "__main__.py":
                raise
