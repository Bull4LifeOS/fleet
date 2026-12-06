"""Tests for the SuperLeader kit packaging metadata."""

import importlib
import pathlib
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _pyproject():
    with (ROOT / "pyproject.toml").open("rb") as handle:
        return tomllib.load(handle)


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
