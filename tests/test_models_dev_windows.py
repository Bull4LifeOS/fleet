"""Windows-style path handling for superleader.models_dev.

Why: a lead hands the reader a path exactly as it was typed. On Windows
that means backslash separators, drive letters and UNC roots, and the
reader must normalise them before touching the disk. On POSIX a backslash
is still a legal filename character, so a file literally named with one
must keep reading. A missing or unreadable path is always an empty result,
never a traceback.
"""

import json
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import models_dev


FIXTURE = {
    "provider-a": {
        "id": "provider-a",
        "models": {
            "model-x": {"id": "model-x", "name": "Model X"},
            "model-free": {"id": "model-free", "name": "Model Free"},
        },
    }
}


def _write(path, body=FIXTURE):
    """Write ``body`` as JSON at ``path``, creating parents, and return it."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(body), encoding="utf-8")
    return path


def _ids(records):
    return sorted(record["id"] for record in records)


def test_relative_backslash_separators_are_normalised(tmp_path, monkeypatch):
    """A relative ``sub\\dir\\api.json`` reads the nested ``sub/dir`` file.

    Why: a caller on Windows writes separators as backslashes, but the
    file on disk sits in real nested folders.
    """
    _write(tmp_path / "sub" / "dir" / "api.json")
    monkeypatch.chdir(tmp_path)
    assert _ids(models_dev.read(r"sub\dir\api.json")) == ["model-free", "model-x"]
    assert _ids(models_dev.ModelsDev(r"sub\dir\api.json").records) == [
        "model-free", "model-x"
    ]


def test_absolute_windows_style_path_is_normalised(tmp_path):
    """An absolute POSIX path spelled with backslashes still reads.

    Why: a Windows-style string may also point at an absolute location;
    every separator is normalised before the read.
    """
    path = _write(tmp_path / "api.json")
    if os.sep == "\\":  # pragma: no cover - native on Windows
        windows = str(path)
    else:
        windows = str(path).replace(os.sep, "\\")
    assert _ids(models_dev.read(windows)) == ["model-free", "model-x"]


@pytest.mark.skipif(os.sep == "\\", reason="drive-letter path is native on Windows")
def test_drive_letter_path_is_normalised_on_posix(tmp_path, monkeypatch):
    """``C:\\work\\api.json`` resolves as the nested ``C:/work`` folder.

    Why: on POSIX the drive is just a folder name; treating the
    backslashes as separators makes a drive-letter path usable instead of
    a single literal filename.
    """
    _write(tmp_path / "C:" / "work" / "api.json")
    monkeypatch.chdir(tmp_path)
    assert _ids(models_dev.read(r"C:\work\api.json")) == ["model-free", "model-x"]
    assert _ids(models_dev.read(Path(r"C:\work\api.json"))) == [
        "model-free", "model-x"
    ]


@pytest.mark.skipif(os.sep == "\\", reason="UNC root is native on Windows")
def test_unc_path_is_normalised_on_posix(tmp_path, monkeypatch):
    """``\\\\server\\share\\api.json`` resolves under the server/share path."""
    _write(tmp_path / "server" / "share" / "api.json")
    monkeypatch.chdir(tmp_path)
    assert _ids(models_dev.read(r"\\server\share\api.json")) == [
        "model-free", "model-x"
    ]


@pytest.mark.skipif(os.sep == "\\", reason="backslash is a separator on Windows")
def test_literal_backslash_filename_still_reads(tmp_path):
    """A file literally named with backslashes on POSIX keeps reading.

    Why: the literal path is tried before the normalised one, so the new
    Windows handling does not change an existing POSIX result.
    """
    literal = _write(tmp_path / r"weird\name.json")
    assert _ids(models_dev.read(literal)) == ["model-free", "model-x"]
    assert _ids(models_dev.read(str(literal))) == ["model-free", "model-x"]


def test_missing_windows_paths_return_empty_without_raising(tmp_path):
    """A missing drive, UNC, relative or null-byte path is just empty."""
    for text in (r"C:\nope\api.json", r"\\server\share\nope.json",
                 r"sub\dir\nope.json", "C:\\nope\\api.json\x00.json"):
        assert models_dev.read(text) == []
        assert models_dev.read(Path(text)) == []
        assert models_dev.read(path=text) == []
        assert models_dev.ModelsDev(text).records == []


def test_unreadable_path_returns_empty_without_raising(tmp_path, monkeypatch):
    """Any OSError from either candidate is an empty result, not a crash."""
    _write(tmp_path / "api.json")

    def boom(*args, **kwargs):
        raise OSError("simulated I/O failure")

    monkeypatch.setattr(Path, "read_bytes", boom)
    assert models_dev.read(str(tmp_path / "api.json")) == []
    assert models_dev.read(r"C:\work\api.json") == []
    assert models_dev.ModelsDev(tmp_path / "api.json").records == []
