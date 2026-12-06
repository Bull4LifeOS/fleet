import json
import os

from superleader import cli


def test_board_init_creates_config(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    rc = cli.main(["board", "init", "--backend", "sqlite"])
    assert rc == 0
    cfg = tmp_path / ".superleader" / "config.json"
    assert cfg.is_file()
    data = json.loads(cfg.read_text(encoding="utf-8"))
    assert data.get("backend") == "sqlite"


def test_board_init_creates_dir(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert not (tmp_path / ".superleader").exists()
    rc = cli.main(["board", "init", "--backend", "sqlite"])
    assert rc == 0
    assert (tmp_path / ".superleader").is_dir()